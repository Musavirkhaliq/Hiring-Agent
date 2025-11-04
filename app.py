import os
from flask import Flask, request, render_template, redirect, url_for, send_file, flash, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
from services.gemini_agent import ResumeRankingAgent
from services.pdf_extractor import extract_text_from_pdf
from services.excel_exporter import export_to_excel
from services.candidate_tracker import CandidateTracker, CandidateStatus
from services.email_service import EmailService
from services.offer_generator import OfferLetterGenerator
from services.ai_hiring_assistant import AIHiringAssistant
from services.ai_chat_assistant import AIChatAssistant
from config import Config
import pandas as pd
import io

app = Flask(__name__)
CORS(app)
app.config.from_object(Config)

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/rank', methods=['POST'])
def rank_resumes():
    if 'job_description' not in request.form:
        flash('No job description provided', 'error')
        return redirect(url_for('index'))

    job_description = request.form['job_description']
    if not job_description:
        flash('Job description cannot be empty', 'error')
        return redirect(url_for('index'))

    question_type = request.form.get('question_type', 'mixed')
    
    # Get custom weights from form
    weights = {}
    try:
        weights['skills'] = int(request.form.get('weight_skills', 30))
        weights['education'] = int(request.form.get('weight_education', 20))
        weights['experience'] = int(request.form.get('weight_experience', 20))
        weights['achievements'] = int(request.form.get('weight_achievements', 15))
        weights['certifications'] = int(request.form.get('weight_certifications', 10))
        weights['cultural_fit'] = int(request.form.get('weight_cultural_fit', 5))
        
        # Validate weights sum to 100
        total = sum(weights.values())
        if total != 100:
            flash(f'Warning: Weights sum to {total}%, normalizing to 100%', 'warning')
    except ValueError:
        flash('Invalid weight values, using defaults', 'warning')
        weights = None

    uploaded_files = request.files.getlist('resumes')
    if not uploaded_files or all(f.filename == '' for f in uploaded_files):
        flash('No resumes uploaded', 'error')
        return redirect(url_for('index'))

    resumes_data = []
    for file in uploaded_files:
        if file and file.filename.endswith('.pdf'):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            text = extract_text_from_pdf(filepath)
            if text:
                resumes_data.append((filename, text))
        else:
            flash(f'Skipping non-PDF file: {file.filename}', 'warning')

    if not resumes_data:
        flash('No valid PDF resumes processed', 'error')
        return redirect(url_for('index'))

    try:
        agent = ResumeRankingAgent()
        results = agent.rank_resumes(resumes_data, job_description, question_type, weights)

        output_filename = "ranked_candidates.xlsx"
        export_to_excel(results, output_filename, job_description)
        
        # Automatically add all candidates to tracking system
        position = request.form.get('position', 'Software Engineer')
        tracker = CandidateTracker()
        
        for result in results:
            # Use extracted email from resume, or generate placeholder if not found
            email = result.get('email')
            if not email:
                # Fallback to placeholder email if not extracted
                email = f"candidate_{result['candidate_name'].replace(' ', '_').lower()}@example.com"
            
            # Use extracted phone or None
            phone = result.get('phone')
            
            candidate_id = tracker.add_candidate(
                candidate_name=result['candidate_name'],
                email=email,
                phone=phone,
                filename=result['filename'],
                match_score=result['match_score'],
                position=position,
                resume_data=result
            )
            # Update status based on match score
            if result['match_score'] >= 60:
                tracker.update_status(candidate_id, CandidateStatus.SCREENING_PASSED, f"Resume screened by AI - Score: {result['match_score']}")
            else:
                tracker.update_status(candidate_id, CandidateStatus.SCREENING_REJECTED, f"Resume screened by AI - Score: {result['match_score']} (below threshold)")

        return render_template('results.html', results=results, job_description=job_description, 
                             output_file=output_filename, question_type=question_type, weights=weights)

    except ValueError as e:
        flash(f"Error: {e}. Please ensure GEMINI_API_KEY is set correctly.", 'error')
        return redirect(url_for('index'))
    except Exception as e:
        flash(f"An unexpected error occurred: {e}", 'error')
        return redirect(url_for('index'))

@app.route('/download/<filename>')
def download_file(filename):
    return send_file(filename, as_attachment=True)

@app.route('/candidates')
def candidates_dashboard():
    """View all candidates and their status."""
    tracker = CandidateTracker()
    candidates = tracker.get_all_candidates()
    summary = tracker.get_pipeline_summary()
    return render_template('candidates.html', candidates=candidates, summary=summary)

@app.route('/candidate/<candidate_id>')
def candidate_detail(candidate_id):
    """View detailed information about a candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('candidates_dashboard'))
    return render_template('candidate_detail_improved.html', candidate=candidate)

@app.route('/schedule_interview/<candidate_id>', methods=['POST'])
def schedule_interview(candidate_id):
    """Schedule an interview for a candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    interview_date = request.form.get('interview_date')
    interview_time = request.form.get('interview_time')
    interview_link = request.form.get('interview_link')
    interviewer = request.form.get('interviewer', '')
    
    tracker.add_interview_details(candidate_id, interview_date, interview_time, interview_link, interviewer)
    
    # Send email if configured
    try:
        email_service = EmailService()
        email_service.send_interview_invitation(
            candidate['email'], candidate['name'], interview_date, 
            interview_time, interview_link, candidate['position']
        )
        flash(f'Interview scheduled and invitation sent to {candidate["name"]}', 'success')
    except ValueError:
        flash(f'Interview scheduled but email not sent (email service not configured)', 'warning')
    
    return redirect(url_for('candidate_detail', candidate_id=candidate_id))

@app.route('/send_offer/<candidate_id>', methods=['POST'])
def send_offer(candidate_id):
    """Send offer letter to a candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    salary = request.form.get('salary')
    start_date = request.form.get('start_date')
    benefits = request.form.get('benefits', '')
    
    # Generate offer letter
    generator = OfferLetterGenerator()
    offer_path = generator.generate_offer_letter(
        candidate['name'], candidate['position'], salary, start_date, benefits
    )
    
    # Update status
    tracker.update_status(candidate_id, CandidateStatus.OFFER_SENT, f"Offer sent: {salary}, start {start_date}")
    
    # Send email if configured
    try:
        email_service = EmailService()
        email_service.send_offer_letter(
            candidate['email'], candidate['name'], 
            candidate['position'], salary, start_date, offer_path
        )
        flash(f'Offer letter sent to {candidate["name"]}', 'success')
    except ValueError:
        flash(f'Offer letter generated but email not sent (email service not configured)', 'warning')
    
    return redirect(url_for('candidate_detail', candidate_id=candidate_id))

@app.route('/reject_candidate/<candidate_id>', methods=['POST'])
def reject_candidate(candidate_id):
    """Reject a candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    feedback = request.form.get('feedback', '')
    
    # Update status
    tracker.update_status(candidate_id, CandidateStatus.REJECTED, "Application rejected")
    
    # Send email if configured
    try:
        email_service = EmailService()
        email_service.send_rejection_email(
            candidate['email'], candidate['name'], 
            candidate['position'], feedback if feedback else None
        )
        flash(f'Rejection email sent to {candidate["name"]}', 'success')
    except ValueError:
        flash(f'Candidate rejected but email not sent (email service not configured)', 'warning')
    
    return redirect(url_for('candidates_dashboard'))

@app.route('/update_status/<candidate_id>', methods=['POST'])
def update_candidate_status(candidate_id):
    """Update candidate status."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    new_status = request.form.get('status')
    notes = request.form.get('notes', '')
    
    try:
        status_enum = CandidateStatus[new_status.upper().replace(' ', '_')]
        tracker.update_status(candidate_id, status_enum, notes)
        flash(f'Status updated for {candidate["name"]}', 'success')
    except KeyError:
        flash('Invalid status', 'error')
    
    return redirect(url_for('candidate_detail', candidate_id=candidate_id))

@app.route('/add_note/<candidate_id>', methods=['POST'])
def add_candidate_note(candidate_id):
    """Add a note to candidate profile."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    note = request.form.get('note')
    if note:
        tracker.add_note(candidate_id, note)
        flash('Note added successfully', 'success')
    
    return redirect(url_for('candidate_detail', candidate_id=candidate_id))

# ============ AI AGENTIC FEATURES ============

@app.route('/ai/analyze_interview/<candidate_id>', methods=['POST'])
def ai_analyze_interview(candidate_id):
    """AI analyzes interview feedback and provides hiring recommendation."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    interview_notes = request.form.get('interview_notes', '')
    
    try:
        assistant = AIHiringAssistant()
        analysis = assistant.analyze_interview_feedback(candidate, interview_notes)
        
        # Add analysis as a note
        tracker.add_note(candidate_id, f"AI Interview Analysis: {analysis.get('recommendation', 'N/A')} - {analysis.get('key_insights', '')}")
        
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/generate_email/<candidate_id>', methods=['POST'])
def ai_generate_email(candidate_id):
    """AI generates personalized email for candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    email_type = request.form.get('email_type', 'follow_up')
    context = {
        'interview_date': request.form.get('interview_date', ''),
        'salary': request.form.get('salary', ''),
        'feedback': request.form.get('feedback', ''),
        'next_steps': request.form.get('next_steps', '')
    }
    
    try:
        assistant = AIHiringAssistant()
        email_body = assistant.generate_personalized_email(candidate, email_type, context)
        
        return jsonify({'success': True, 'email_body': email_body})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/suggest_salary/<candidate_id>', methods=['GET'])
def ai_suggest_salary(candidate_id):
    """AI suggests salary range for candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    location = request.args.get('location', 'US')
    
    try:
        assistant = AIHiringAssistant()
        salary_data = assistant.suggest_salary_range(candidate, candidate['position'], location)
        
        return jsonify({'success': True, 'salary_data': salary_data})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/compare_candidates', methods=['POST'])
def ai_compare_candidates():
    """AI compares multiple candidates and provides ranking."""
    candidate_ids = request.json.get('candidate_ids', [])
    position = request.json.get('position', '')
    criteria = request.json.get('criteria', '')
    
    if len(candidate_ids) < 2:
        return jsonify({'success': False, 'message': 'Need at least 2 candidates'}), 400
    
    tracker = CandidateTracker()
    candidates = [tracker.get_candidate(cid) for cid in candidate_ids]
    candidates = [c for c in candidates if c]  # Filter out None
    
    if len(candidates) < 2:
        return jsonify({'success': False, 'message': 'Invalid candidate IDs'}), 400
    
    try:
        assistant = AIHiringAssistant()
        comparison = assistant.compare_candidates(candidates, position, criteria)
        
        return jsonify({'success': True, 'comparison': comparison})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/generate_followup_questions/<candidate_id>', methods=['POST'])
def ai_generate_followup_questions(candidate_id):
    """AI generates follow-up interview questions based on previous answers."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    previous_answers = request.form.get('previous_answers', '')
    
    try:
        assistant = AIHiringAssistant()
        questions = assistant.generate_interview_followup_questions(candidate, previous_answers)
        
        return jsonify({'success': True, 'questions': questions})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/smart_match', methods=['POST'])
def ai_smart_match():
    """AI suggests best candidates for a new position."""
    job_description = request.form.get('job_description', '')
    position = request.form.get('position', '')
    limit = int(request.form.get('limit', 5))
    
    if not job_description or not position:
        return jsonify({'success': False, 'message': 'Job description and position required'}), 400
    
    tracker = CandidateTracker()
    all_candidates = tracker.get_all_candidates()
    
    try:
        assistant = AIHiringAssistant()
        matches = assistant.suggest_best_candidates_for_position(
            all_candidates, job_description, position, limit
        )
        
        return jsonify({'success': True, 'matches': matches})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/generate_rejection_feedback/<candidate_id>', methods=['POST'])
def ai_generate_rejection_feedback(candidate_id):
    """AI generates constructive rejection feedback."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    reason = request.form.get('reason', '')
    
    try:
        assistant = AIHiringAssistant()
        feedback = assistant.generate_rejection_feedback(candidate, reason)
        
        return jsonify({'success': True, 'feedback': feedback})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/pipeline_analysis', methods=['GET'])
def ai_pipeline_analysis():
    """AI analyzes hiring pipeline and provides insights."""
    tracker = CandidateTracker()
    pipeline_data = tracker.get_pipeline_summary()
    candidates = tracker.get_all_candidates()
    
    try:
        assistant = AIHiringAssistant()
        analysis = assistant.analyze_hiring_pipeline(pipeline_data, candidates)
        
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai_assistant')
def ai_assistant_dashboard():
    """AI Assistant dashboard with all agentic features."""
    tracker = CandidateTracker()
    candidates = tracker.get_all_candidates()
    summary = tracker.get_pipeline_summary()
    return render_template('ai_assistant.html', candidates=candidates, summary=summary)

@app.route('/ai/chat', methods=['POST'])
def ai_chat():
    """Conversational AI assistant endpoint."""
    user_message = request.json.get('message', '')
    context = request.json.get('context', {})
    
    if not user_message:
        return jsonify({'success': False, 'message': 'No message provided'}), 400
    
    try:
        chat_assistant = AIChatAssistant()
        response = chat_assistant.chat(user_message, context)
        return jsonify({'success': True, 'response': response})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/interview_strategy/<candidate_id>', methods=['GET'])
def ai_interview_strategy(candidate_id):
    """Get AI-suggested interview strategy for candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        chat_assistant = AIChatAssistant()
        strategy = chat_assistant.suggest_interview_strategy(candidate, candidate['position'])
        return jsonify({'success': True, 'strategy': strategy})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/risk_analysis/<candidate_id>', methods=['GET'])
def ai_risk_analysis(candidate_id):
    """Get AI risk analysis for candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        chat_assistant = AIChatAssistant()
        risk_analysis = chat_assistant.analyze_candidate_risk(candidate)
        return jsonify({'success': True, 'risk_analysis': risk_analysis})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/onboarding_plan/<candidate_id>', methods=['GET'])
def ai_onboarding_plan(candidate_id):
    """Generate AI onboarding plan for hired candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        chat_assistant = AIChatAssistant()
        plan = chat_assistant.generate_onboarding_plan(candidate)
        return jsonify({'success': True, 'onboarding_plan': plan})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ============ HIRING MANAGER UI ROUTES ============

@app.route('/hiring_manager')
def hiring_manager_dashboard():
    """Main hiring manager dashboard."""
    tracker = CandidateTracker()
    candidates = tracker.get_all_candidates()
    summary = tracker.get_pipeline_summary()
    
    # Calculate additional metrics
    total = len(candidates)
    avg_score = sum(c.get('match_score', 0) for c in candidates) / total if total > 0 else 0
    
    # Get candidates by key stages
    screening_passed = tracker.get_candidates_by_status(CandidateStatus.SCREENING_PASSED)
    phone_screen_scheduled = tracker.get_candidates_by_status(CandidateStatus.PHONE_SCREEN_SCHEDULED)
    interview_scheduled = tracker.get_candidates_by_status(CandidateStatus.INTERVIEW_SCHEDULED)
    offer_sent = tracker.get_candidates_by_status(CandidateStatus.OFFER_SENT)
    
    return render_template('hiring_manager.html', 
                         candidates=candidates,
                         summary=summary,
                         total=total,
                         avg_score=avg_score,
                         screening_passed=screening_passed,
                         phone_screen_scheduled=phone_screen_scheduled,
                         interview_scheduled=interview_scheduled,
                         offer_sent=offer_sent)

@app.route('/hiring_manager/phone_screen/<candidate_id>', methods=['GET', 'POST'])
def phone_screen_management(candidate_id):
    """Schedule or complete phone screen."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('hiring_manager_dashboard'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'schedule':
            date = request.form.get('date')
            time = request.form.get('time')
            screener = request.form.get('screener')
            duration = request.form.get('duration', '30 minutes')
            
            tracker.add_phone_screen(candidate_id, date, time, screener, duration)
            
            # Send email
            if request.form.get('send_email') == 'yes':
                try:
                    email_service = EmailService()
                    email_service.send_interview_invitation(
                        candidate['email'], candidate['name'], date, 
                        time, "Phone Call", candidate['position']
                    )
                    flash(f'Phone screen scheduled and invitation sent to {candidate["name"]}', 'success')
                except ValueError:
                    flash(f'Phone screen scheduled but email not sent (email service not configured)', 'warning')
            else:
                flash(f'Phone screen scheduled for {candidate["name"]}', 'success')
        
        elif action == 'complete':
            notes = request.form.get('notes')
            outcome = request.form.get('outcome')
            
            tracker.complete_phone_screen(candidate_id, notes, outcome)
            
            if outcome == 'Reject':
                reason = request.form.get('rejection_reason', 'Did not meet qualifications')
                tracker.reject_candidate(candidate_id, reason, 'Phone Screen')
                
                if request.form.get('send_rejection_email') == 'yes':
                    try:
                        email_service = EmailService()
                        email_service.send_rejection_email(
                            candidate['email'], candidate['name'], 
                            candidate['position'], reason
                        )
                    except ValueError:
                        pass
            
            flash(f'Phone screen completed - Outcome: {outcome}', 'success')
        
        return redirect(url_for('candidate_detail', candidate_id=candidate_id))
    
    return render_template('phone_screen.html', candidate=candidate)

@app.route('/hiring_manager/assessment/<candidate_id>', methods=['GET', 'POST'])
def assessment_management(candidate_id):
    """Send or record assessment."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('hiring_manager_dashboard'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'send':
            assessment_type = request.form.get('assessment_type')
            link = request.form.get('link')
            deadline = request.form.get('deadline')
            
            tracker.send_assessment(candidate_id, assessment_type, link, deadline)
            
            if request.form.get('send_email') == 'yes':
                try:
                    email_service = EmailService()
                    email_service.send_status_update(
                        candidate['email'], candidate['name'],
                        f"{assessment_type} - Next Step",
                        f"Please complete the {assessment_type} by {deadline}. Access it here: {link}"
                    )
                    flash(f'Assessment sent to {candidate["name"]}', 'success')
                except ValueError:
                    flash(f'Assessment recorded but email not sent', 'warning')
            else:
                flash(f'Assessment sent to {candidate["name"]}', 'success')
        
        elif action == 'record':
            score = int(request.form.get('score', 0))
            passing_score = int(request.form.get('passing_score', 70))
            notes = request.form.get('notes', '')
            passed = score >= passing_score
            
            tracker.complete_assessment(candidate_id, score, passed, notes)
            
            if passed:
                flash(f'Assessment passed (Score: {score}/{passing_score})', 'success')
            else:
                flash(f'Assessment failed (Score: {score}/{passing_score})', 'warning')
                if request.form.get('auto_reject') == 'yes':
                    tracker.reject_candidate(candidate_id, 
                                           f"Assessment score {score} below threshold {passing_score}",
                                           "Technical Assessment")
        
        return redirect(url_for('candidate_detail', candidate_id=candidate_id))
    
    return render_template('assessment.html', candidate=candidate)

@app.route('/hiring_manager/interview_round/<candidate_id>', methods=['GET', 'POST'])
def interview_round_management(candidate_id):
    """Schedule or complete interview round."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('hiring_manager_dashboard'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'schedule':
            round_type = request.form.get('round_type')
            date = request.form.get('date')
            time = request.form.get('time')
            link = request.form.get('link')
            interviewers_input = request.form.get('interviewers', '')
            interviewers = [i.strip() for i in interviewers_input.split(',')] if interviewers_input else []
            
            tracker.add_interview_round(candidate_id, round_type, date, time, link, interviewers)
            
            if request.form.get('send_email') == 'yes':
                try:
                    email_service = EmailService()
                    email_service.send_interview_invitation(
                        candidate['email'], candidate['name'], date, 
                        time, link, candidate['position']
                    )
                    flash(f'Interview scheduled and invitation sent', 'success')
                except ValueError:
                    flash(f'Interview scheduled but email not sent', 'warning')
            else:
                flash(f'Interview scheduled', 'success')
        
        elif action == 'complete':
            round_idx = int(request.form.get('round_index', 0))
            feedback = request.form.get('feedback')
            rating = int(request.form.get('rating', 5))
            
            tracker.complete_interview_round(candidate_id, round_idx, feedback, rating)
            flash(f'Interview round completed - Rating: {rating}/10', 'success')
        
        return redirect(url_for('candidate_detail', candidate_id=candidate_id))
    
    return render_template('interview_round.html', candidate=candidate)

@app.route('/hiring_manager/reference_check/<candidate_id>', methods=['GET', 'POST'])
def reference_check_management(candidate_id):
    """Manage reference checks."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('hiring_manager_dashboard'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'add':
            name = request.form.get('name')
            relationship = request.form.get('relationship')
            contact = request.form.get('contact')
            
            tracker.add_reference_check(candidate_id, name, relationship, contact)
            flash(f'Reference check added for {name}', 'success')
        
        elif action == 'complete':
            ref_idx = int(request.form.get('reference_index', 0))
            feedback = request.form.get('feedback')
            recommendation = request.form.get('recommendation')
            
            tracker.complete_reference_check(candidate_id, ref_idx, feedback, recommendation)
            flash(f'Reference check completed', 'success')
        
        return redirect(url_for('candidate_detail', candidate_id=candidate_id))
    
    return render_template('reference_check.html', candidate=candidate)

@app.route('/hiring_manager/offer/<candidate_id>', methods=['GET', 'POST'])
def offer_management(candidate_id):
    """Manage offer process."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('hiring_manager_dashboard'))
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'approve':
            salary = request.form.get('salary')
            start_date = request.form.get('start_date')
            benefits = request.form.get('benefits', '')
            equity = request.form.get('equity', '')
            
            tracker.set_offer_details(candidate_id, salary, start_date, benefits, equity)
            flash(f'Offer approved for {candidate["name"]}', 'success')
            
            if request.form.get('send_now') == 'yes':
                generator = OfferLetterGenerator()
                offer_path = generator.generate_offer_letter(
                    candidate['name'], candidate['position'], salary, start_date, benefits
                )
                
                tracker.send_offer(candidate_id)
                
                try:
                    email_service = EmailService()
                    email_service.send_offer_letter(
                        candidate['email'], candidate['name'], 
                        candidate['position'], salary, start_date, offer_path
                    )
                    flash(f'Offer letter sent to {candidate["name"]}', 'success')
                except ValueError:
                    flash(f'Offer letter generated but email not sent', 'warning')
        
        elif action == 'record_response':
            response = request.form.get('response')
            notes = request.form.get('notes', '')
            
            tracker.record_offer_response(candidate_id, response, notes)
            
            if response == 'accepted':
                tracker.update_status(candidate_id, CandidateStatus.HIRED, "Offer accepted - Ready for onboarding")
                flash(f'🎉 Congratulations! {candidate["name"]} accepted the offer!', 'success')
            elif response == 'declined':
                flash(f'Candidate declined the offer', 'warning')
            else:
                flash(f'Candidate is negotiating', 'info')
        
        return redirect(url_for('candidate_detail', candidate_id=candidate_id))
    
    return render_template('offer_management.html', candidate=candidate)

@app.route('/hiring_manager/reject/<candidate_id>', methods=['POST'])
def reject_candidate_advanced(candidate_id):
    """Reject candidate with stage and reason."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    stage = request.form.get('stage')
    reason = request.form.get('reason')
    feedback = request.form.get('feedback', '')
    
    tracker.reject_candidate(candidate_id, reason, stage)
    
    if request.form.get('send_email') == 'yes':
        try:
            email_service = EmailService()
            email_service.send_rejection_email(
                candidate['email'], candidate['name'], 
                candidate['position'], feedback if feedback else None
            )
            flash(f'Rejection email sent to {candidate["name"]}', 'success')
        except ValueError:
            flash(f'Candidate rejected but email not sent', 'warning')
    else:
        flash(f'Candidate {candidate["name"]} rejected at {stage} stage', 'success')
    
    return redirect(url_for('hiring_manager_dashboard'))

@app.route('/hiring_manager/auto_screen', methods=['POST'])
def auto_screen_candidates():
    """Auto-screen all candidates with a threshold."""
    tracker = CandidateTracker()
    threshold = int(request.form.get('threshold', 60))
    
    candidates = tracker.get_candidates_by_status(CandidateStatus.APPLIED)
    passed = 0
    rejected = 0
    
    for candidate in candidates:
        if tracker.auto_screen_candidate(candidate['id'], threshold):
            passed += 1
        else:
            rejected += 1
    
    flash(f'Auto-screening complete: {passed} passed, {rejected} rejected (threshold: {threshold})', 'success')
    return redirect(url_for('hiring_manager_dashboard'))

@app.route('/stage/info/<candidate_id>', methods=['GET'])
def get_stage_info(candidate_id):
    """Get current stage information and available actions."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        stage_info = tracker.get_stage_info(candidate_id)
        return jsonify({'success': True, 'stage_info': stage_info, 'candidate': candidate})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/stage/fill_response/<candidate_id>', methods=['POST'])
def fill_stage_response(candidate_id):
    """Fill response for current stage."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        response_data = request.json.get('response_data', {})
        tracker.fill_stage_response(candidate_id, response_data)
        
        return jsonify({'success': True, 'message': 'Stage response saved'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/stage/move_next/<candidate_id>', methods=['POST'])
def move_to_next_stage(candidate_id):
    """Move candidate to next stage."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        next_status = request.json.get('next_status')
        notes = request.json.get('notes', '')
        response_data = request.json.get('response_data', {})
        
        # Fill response first
        if response_data:
            tracker.fill_stage_response(candidate_id, response_data)
        
        # Move to next stage
        tracker.move_to_next_stage(candidate_id, next_status, notes)
        
        flash(f'Candidate moved to {next_status}', 'success')
        return jsonify({'success': True, 'message': f'Moved to {next_status}'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/stage/reject/<candidate_id>', methods=['POST'])
def reject_at_stage(candidate_id):
    """Reject candidate at current stage."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        reason = request.json.get('reason', 'Did not meet requirements')
        stage = candidate['status']
        feedback = request.json.get('feedback', '')
        send_email = request.json.get('send_email', False)
        
        tracker.reject_candidate(candidate_id, reason, stage)
        
        if send_email:
            try:
                email_service = EmailService()
                email_service.send_rejection_email(
                    candidate['email'], candidate['name'], 
                    candidate['position'], feedback if feedback else None
                )
            except ValueError:
                pass
        
        flash(f'Candidate rejected at {stage} stage', 'success')
        return jsonify({'success': True, 'message': 'Candidate rejected'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ============ AI-POWERED STAGE ASSISTANCE ============

@app.route('/ai/stage/screening_recommendation/<candidate_id>', methods=['POST'])
def ai_screening_recommendation(candidate_id):
    """Get AI recommendation for screening stage."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        job_description = request.json.get('job_description', '')
        assistant = AIHiringAssistant()
        recommendation = assistant.ai_screening_recommendation(candidate, job_description)
        return jsonify({'success': True, 'recommendation': recommendation})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/phone_screen_questions/<candidate_id>', methods=['GET'])
def ai_phone_screen_questions(candidate_id):
    """Get AI-generated phone screen questions."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        assistant = AIHiringAssistant()
        questions = assistant.ai_phone_screen_questions(candidate)
        return jsonify({'success': True, 'questions': questions})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/phone_screen_analysis/<candidate_id>', methods=['POST'])
def ai_phone_screen_analysis(candidate_id):
    """Get AI analysis of phone screen."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        notes = request.json.get('notes', '')
        assistant = AIHiringAssistant()
        analysis = assistant.ai_phone_screen_analysis(candidate, notes)
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/assessment_design/<candidate_id>', methods=['GET'])
def ai_assessment_design(candidate_id):
    """Get AI-designed assessment for candidate."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        assistant = AIHiringAssistant()
        assessment = assistant.ai_assessment_design(candidate, candidate['position'])
        return jsonify({'success': True, 'assessment': assessment})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/assessment_evaluation/<candidate_id>', methods=['POST'])
def ai_assessment_evaluation(candidate_id):
    """Get AI evaluation of assessment results."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        score = int(request.json.get('score', 0))
        notes = request.json.get('notes', '')
        assistant = AIHiringAssistant()
        evaluation = assistant.ai_assessment_evaluation(candidate, score, notes)
        return jsonify({'success': True, 'evaluation': evaluation})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/interview_questions/<candidate_id>', methods=['POST'])
def ai_interview_questions(candidate_id):
    """Get AI-generated interview questions."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        round_type = request.json.get('round_type', 'first_round')
        assistant = AIHiringAssistant()
        questions = assistant.ai_interview_questions_generator(candidate, round_type)
        return jsonify({'success': True, 'questions': questions})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/interview_evaluation/<candidate_id>', methods=['POST'])
def ai_interview_evaluation(candidate_id):
    """Get AI evaluation of interview performance."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        feedback = request.json.get('feedback', '')
        rating = int(request.json.get('rating', 5))
        assistant = AIHiringAssistant()
        evaluation = assistant.ai_interview_evaluation(candidate, feedback, rating)
        return jsonify({'success': True, 'evaluation': evaluation})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/reference_questions/<candidate_id>', methods=['GET'])
def ai_reference_questions(candidate_id):
    """Get AI-generated reference check questions."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        assistant = AIHiringAssistant()
        questions = assistant.ai_reference_check_questions(candidate)
        return jsonify({'success': True, 'questions': questions})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/offer_recommendation/<candidate_id>', methods=['GET'])
def ai_offer_recommendation(candidate_id):
    """Get AI-powered offer recommendation."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        assistant = AIHiringAssistant()
        recommendation = assistant.ai_offer_recommendation(candidate)
        return jsonify({'success': True, 'recommendation': recommendation})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/ai/stage/negotiation_strategy/<candidate_id>', methods=['POST'])
def ai_negotiation_strategy(candidate_id):
    """Get AI negotiation strategy."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        return jsonify({'success': False, 'message': 'Candidate not found'}), 404
    
    try:
        counter_offer = request.json.get('counter_offer', '')
        assistant = AIHiringAssistant()
        strategy = assistant.ai_negotiation_strategy(candidate, counter_offer)
        return jsonify({'success': True, 'strategy': strategy})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/rescreen_candidate/<candidate_id>', methods=['GET', 'POST'])
def rescreen_candidate(candidate_id):
    """Rescreen a candidate with updated job description or criteria."""
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        flash('Candidate not found', 'error')
        return redirect(url_for('candidates_dashboard'))
    
    if request.method == 'POST':
        job_description = request.form.get('job_description')
        question_type = request.form.get('question_type', 'mixed')
        
        # Get custom weights from form
        weights = {}
        try:
            weights['skills'] = int(request.form.get('weight_skills', 30))
            weights['education'] = int(request.form.get('weight_education', 20))
            weights['experience'] = int(request.form.get('weight_experience', 20))
            weights['achievements'] = int(request.form.get('weight_achievements', 15))
            weights['certifications'] = int(request.form.get('weight_certifications', 10))
            weights['cultural_fit'] = int(request.form.get('weight_cultural_fit', 5))
            
            # Validate weights sum to 100
            total = sum(weights.values())
            if total != 100:
                flash(f'Warning: Weights sum to {total}%, normalizing to 100%', 'warning')
        except ValueError:
            flash('Invalid weight values, using defaults', 'warning')
            weights = None
        
        # Get the resume file
        resume_path = os.path.join(app.config['UPLOAD_FOLDER'], candidate['filename'])
        
        if not os.path.exists(resume_path):
            flash('Resume file not found. Cannot rescreen.', 'error')
            return redirect(url_for('candidate_detail', candidate_id=candidate_id))
        
        # Extract text from resume
        resume_text = extract_text_from_pdf(resume_path)
        
        if not resume_text:
            flash('Could not extract text from resume', 'error')
            return redirect(url_for('candidate_detail', candidate_id=candidate_id))
        
        try:
            # Re-run AI screening
            agent = ResumeRankingAgent()
            results = agent.rank_resumes(
                [(candidate['filename'], resume_text)], 
                job_description, 
                question_type, 
                weights
            )
            
            if results:
                new_result = results[0]
                old_score = candidate['match_score']
                new_score = new_result['match_score']
                
                # Update candidate data
                tracker.update_candidate_screening(
                    candidate_id,
                    new_score,
                    new_result
                )
                
                # Add note about rescreening
                score_change = new_score - old_score
                change_text = f"+{score_change}" if score_change > 0 else str(score_change)
                tracker.add_note(
                    candidate_id, 
                    f"Candidate rescreened. Score changed from {old_score} to {new_score} ({change_text})"
                )
                
                # Update status based on new score
                threshold = int(request.form.get('threshold', 60))
                if new_score >= threshold:
                    if candidate['status'] in ['Screening Rejected', 'Rejected']:
                        tracker.update_status(
                            candidate_id, 
                            CandidateStatus.SCREENING_PASSED, 
                            f"Rescreened - Score: {new_score} (meets threshold {threshold})"
                        )
                        flash(f'Candidate rescreened successfully! Score: {new_score}/100 - Status updated to Screening Passed', 'success')
                    else:
                        tracker.update_status(
                            candidate_id, 
                            CandidateStatus.SCREENING_PASSED, 
                            f"Rescreened - Score: {new_score}"
                        )
                        flash(f'Candidate rescreened successfully! New score: {new_score}/100', 'success')
                else:
                    tracker.update_status(
                        candidate_id, 
                        CandidateStatus.SCREENING_REJECTED, 
                        f"Rescreened - Score: {new_score} (below threshold {threshold})"
                    )
                    flash(f'Candidate rescreened. Score: {new_score}/100 - Below threshold', 'warning')
                
                return redirect(url_for('candidate_detail', candidate_id=candidate_id))
            else:
                flash('Error during rescreening', 'error')
                return redirect(url_for('candidate_detail', candidate_id=candidate_id))
                
        except Exception as e:
            flash(f'Error during rescreening: {str(e)}', 'error')
            return redirect(url_for('candidate_detail', candidate_id=candidate_id))
    
    # GET request - show rescreen form
    return render_template('rescreen_candidate.html', candidate=candidate)

if __name__ == '__main__':
    app.run(debug=True,port=5003)
