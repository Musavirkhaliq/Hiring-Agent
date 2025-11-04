"""Complete hiring manager CLI for managing the entire hiring process."""
import os
from dotenv import load_dotenv
from services.pdf_extractor import load_resumes_from_folder
from services.gemini_agent import ResumeRankingAgent
from services.excel_exporter import export_to_excel
from services.candidate_tracker import CandidateTracker, CandidateStatus
from services.email_service import EmailService
from services.offer_generator import OfferLetterGenerator
from services.ai_hiring_assistant import AIHiringAssistant


def display_menu():
    """Display main menu options."""
    print("\n" + "=" * 60)
    print("HIRING MANAGER - AI-Powered Hiring Agent")
    print("=" * 60)
    print("📋 CANDIDATE MANAGEMENT")
    print("1.  Screen New Candidates (Resume Review)")
    print("2.  View All Candidates")
    print("3.  View Candidates by Status")
    print("4.  Manage Candidate Stage (NEW!)")
    print("\n🤖 AI-POWERED FEATURES")
    print("5.  AI Screening Recommendation")
    print("6.  AI Phone Screen Questions")
    print("7.  AI Assessment Design")
    print("8.  AI Interview Questions")
    print("9.  AI Offer Recommendation")
    print("\n📞 STAGE ACTIONS")
    print("10. Schedule Phone Screen")
    print("11. Complete Phone Screen")
    print("12. Send Technical Assessment")
    print("13. Record Assessment Results")
    print("14. Schedule Interview Round")
    print("15. Complete Interview Round")
    print("16. Initiate Reference Check")
    print("17. Approve & Send Offer")
    print("18. Record Offer Response")
    print("19. Reject Candidate")
    print("\n📊 REPORTING")
    print("20. View Pipeline Summary")
    print("21. Send Status Update")
    print("22. Exit")
    print("=" * 60)


def screen_candidates():
    """Screen new candidates from resumes folder with auto-screening."""
    print("\n📁 Loading resumes from 'resumes/' folder...")
    resumes = load_resumes_from_folder("resumes")
    
    if not resumes:
        print("\n⚠️  No resumes found. Please add PDF files to the 'resumes/' folder.")
        return
    
    print(f"\n✓ Loaded {len(resumes)} resume(s)")
    
    # Get job details
    position = input("\nEnter position title: ").strip()
    
    print("\nEnter the job description/requirements:")
    print("(Press Enter twice when done)")
    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    job_description = "\n".join(lines).strip()
    
    if not job_description:
        print("\n⚠️  No job description provided.")
        return
    
    # Get screening threshold
    threshold = input("\nEnter minimum score threshold (default 60): ").strip()
    min_score = int(threshold) if threshold.isdigit() else 60
    
    # Get question type
    print("\nSelect Interview Question Type:")
    print("1. Mixed (Default)")
    print("2. Technical")
    print("3. Behavioral")
    print("4. Coding")
    print("5. Situational")
    
    question_type_map = {"1": "mixed", "2": "technical", "3": "behavioral", "4": "coding", "5": "situational"}
    choice = input("Enter choice (1-5) [Press Enter for default]: ").strip()
    question_type = question_type_map.get(choice, "mixed")
    
    # Analyze resumes
    try:
        agent = ResumeRankingAgent()
        results = agent.rank_resumes(resumes, job_description, question_type)
        
        # Display results
        print("\n" + "=" * 60)
        print("SCREENING RESULTS")
        print("=" * 60)
        
        tracker = CandidateTracker()
        passed_count = 0
        rejected_count = 0
        
        for rank, result in enumerate(results, 1):
            print(f"\n{rank}. {result['candidate_name']}")
            print(f"   Score: {result['match_score']}/100")
            print(f"   Rationale: {result['rationale'][:150]}...")
            
            # Ask for candidate email
            email = input(f"   Enter email for {result['candidate_name']} (or press Enter to skip): ").strip()
            
            if email:
                # Add to tracker
                candidate_id = tracker.add_candidate(
                    candidate_name=result['candidate_name'],
                    email=email,
                    filename=result['filename'],
                    match_score=result['match_score'],
                    position=position,
                    resume_data=result
                )
                
                # Auto-screen based on threshold
                passed = tracker.auto_screen_candidate(candidate_id, min_score)
                
                if passed:
                    passed_count += 1
                    print(f"   ✅ PASSED screening (Score: {result['match_score']} >= {min_score})")
                    print(f"   ✓ Added to tracking system (ID: {candidate_id})")
                    
                    # Send confirmation email
                    send_email = input("   Send application received email? (y/n): ").strip().lower()
                    if send_email == 'y':
                        try:
                            email_service = EmailService()
                            if email_service.send_application_received(email, result['candidate_name']):
                                print("   ✓ Email sent successfully")
                        except ValueError as e:
                            print(f"   ✗ Email service not configured: {e}")
                else:
                    rejected_count += 1
                    print(f"   ❌ REJECTED (Score: {result['match_score']} < {min_score})")
                    
                    # Ask if rejection email should be sent
                    send_rejection = input("   Send rejection email? (y/n): ").strip().lower()
                    if send_rejection == 'y':
                        try:
                            email_service = EmailService()
                            email_service.send_rejection_email(
                                email, result['candidate_name'], position,
                                f"Your qualifications didn't meet our minimum requirements for this role."
                            )
                            print("   ✓ Rejection email sent")
                        except ValueError as e:
                            print(f"   ✗ Email service not configured: {e}")
        
        # Export to Excel
        export_to_excel(results, "ranked_candidates.xlsx", job_description)
        print(f"\n" + "=" * 60)
        print(f"SCREENING SUMMARY")
        print(f"=" * 60)
        print(f"Total Candidates: {len(results)}")
        print(f"Passed Screening: {passed_count} ({passed_count/len(results)*100:.1f}%)")
        print(f"Rejected: {rejected_count} ({rejected_count/len(results)*100:.1f}%)")
        print(f"\n✓ Results exported to ranked_candidates.xlsx")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")


def view_all_candidates():
    """View all candidates in the system."""
    tracker = CandidateTracker()
    candidates = tracker.get_all_candidates()
    
    if not candidates:
        print("\n⚠️  No candidates in the system.")
        return
    
    print("\n" + "=" * 60)
    print(f"ALL CANDIDATES ({len(candidates)})")
    print("=" * 60)
    
    for candidate in candidates:
        print(f"\nID: {candidate['id']}")
        print(f"Name: {candidate['name']}")
        print(f"Email: {candidate['email']}")
        print(f"Position: {candidate['position']}")
        print(f"Score: {candidate['match_score']}/100")
        print(f"Status: {candidate['status']}")


def view_candidates_by_status():
    """View candidates filtered by status."""
    print("\nSelect Status:")
    statuses = list(CandidateStatus)
    for idx, status in enumerate(statuses, 1):
        print(f"{idx}. {status.value}")
    
    choice = input("\nEnter choice: ").strip()
    try:
        status_idx = int(choice) - 1
        if 0 <= status_idx < len(statuses):
            selected_status = statuses[status_idx]
            
            tracker = CandidateTracker()
            candidates = tracker.get_candidates_by_status(selected_status)
            
            if not candidates:
                print(f"\n⚠️  No candidates with status '{selected_status.value}'")
                return
            
            print("\n" + "=" * 60)
            print(f"CANDIDATES - {selected_status.value} ({len(candidates)})")
            print("=" * 60)
            
            for candidate in candidates:
                print(f"\nID: {candidate['id']}")
                print(f"Name: {candidate['name']}")
                print(f"Email: {candidate['email']}")
                print(f"Position: {candidate['position']}")
                print(f"Score: {candidate['match_score']}/100")
        else:
            print("Invalid choice")
    except ValueError:
        print("Invalid input")


def schedule_phone_screen():
    """Schedule a phone screening call."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nScheduling phone screen for: {candidate['name']}")
    print(f"Current Status: {candidate['status']}")
    
    date = input("Enter date (e.g., January 15, 2025): ").strip()
    time = input("Enter time (e.g., 2:00 PM EST): ").strip()
    screener = input("Enter screener name: ").strip()
    duration = input("Enter duration (default: 30 minutes): ").strip() or "30 minutes"
    
    tracker.add_phone_screen(candidate_id, date, time, screener, duration)
    
    # Send email
    send_email = input("\nSend phone screen invitation email? (y/n): ").strip().lower()
    if send_email == 'y':
        try:
            email_service = EmailService()
            # Reuse interview invitation template
            if email_service.send_interview_invitation(
                candidate['email'], candidate['name'], date, 
                time, "Phone Call", candidate['position']
            ):
                print("✓ Phone screen invitation sent successfully")
        except ValueError as e:
            print(f"✗ Email service not configured: {e}")
    
    print(f"\n✓ Phone screen scheduled for {candidate['name']}")


def complete_phone_screen():
    """Complete phone screening with outcome."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nCompleting phone screen for: {candidate['name']}")
    
    print("\nEnter screening notes:")
    notes = input().strip()
    
    print("\nOutcome:")
    print("1. Proceed to Assessment")
    print("2. Proceed to Interview")
    print("3. Reject")
    print("4. On Hold")
    
    choice = input("Enter choice (1-4): ").strip()
    outcome_map = {
        "1": "Proceed to Assessment",
        "2": "Proceed to Interview",
        "3": "Reject",
        "4": "On Hold"
    }
    outcome = outcome_map.get(choice, "Pending")
    
    tracker.complete_phone_screen(candidate_id, notes, outcome)
    
    if outcome == "Reject":
        reason = input("Enter rejection reason: ").strip()
        tracker.reject_candidate(candidate_id, reason, "Phone Screen")
        
        send_email = input("Send rejection email? (y/n): ").strip().lower()
        if send_email == 'y':
            try:
                email_service = EmailService()
                email_service.send_rejection_email(
                    candidate['email'], candidate['name'], 
                    candidate['position'], reason
                )
                print("✓ Rejection email sent")
            except ValueError as e:
                print(f"✗ Email service not configured: {e}")
    
    print(f"\n✓ Phone screen completed - Outcome: {outcome}")


def send_assessment():
    """Send technical/skill assessment to candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nSending assessment to: {candidate['name']}")
    
    print("\nAssessment Type:")
    print("1. Technical Coding Challenge")
    print("2. System Design")
    print("3. Take-Home Project")
    print("4. Skills Test")
    print("5. Other")
    
    choice = input("Enter choice (1-5): ").strip()
    assessment_map = {
        "1": "Technical Coding Challenge",
        "2": "System Design",
        "3": "Take-Home Project",
        "4": "Skills Test",
        "5": "Other"
    }
    assessment_type = assessment_map.get(choice, "Assessment")
    
    if choice == "5":
        assessment_type = input("Enter assessment type: ").strip()
    
    link = input("Enter assessment link/platform: ").strip()
    deadline = input("Enter deadline (e.g., January 20, 2025): ").strip()
    
    tracker.send_assessment(candidate_id, assessment_type, link, deadline)
    
    # Send email
    send_email = input("\nSend assessment email? (y/n): ").strip().lower()
    if send_email == 'y':
        try:
            email_service = EmailService()
            email_service.send_status_update(
                candidate['email'], candidate['name'],
                f"{assessment_type} - Next Step",
                f"Please complete the {assessment_type} by {deadline}. Access it here: {link}"
            )
            print("✓ Assessment email sent")
        except ValueError as e:
            print(f"✗ Email service not configured: {e}")
    
    print(f"\n✓ Assessment sent to {candidate['name']}")


def record_assessment_results():
    """Record assessment completion and results."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nRecording assessment results for: {candidate['name']}")
    
    score = input("Enter score (0-100): ").strip()
    score = int(score) if score.isdigit() else 0
    
    passing_score = input("Enter passing score threshold (default 70): ").strip()
    passing_score = int(passing_score) if passing_score.isdigit() else 70
    
    passed = score >= passing_score
    
    notes = input("Enter notes (optional): ").strip()
    
    tracker.complete_assessment(candidate_id, score, passed, notes)
    
    if passed:
        print(f"\n✅ Assessment PASSED (Score: {score}/{passing_score})")
        print("Candidate can proceed to interview stage")
    else:
        print(f"\n❌ Assessment FAILED (Score: {score}/{passing_score})")
        reject = input("Reject candidate? (y/n): ").strip().lower()
        if reject == 'y':
            tracker.reject_candidate(candidate_id, 
                                    f"Assessment score {score} below threshold {passing_score}",
                                    "Technical Assessment")


def schedule_interview_round():
    """Schedule an interview round for a candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nScheduling interview for: {candidate['name']}")
    print(f"Current Status: {candidate['status']}")
    
    print("\nInterview Round:")
    print("1. First Round (Technical/Behavioral)")
    print("2. Second Round (Team/Manager)")
    print("3. Final Round (Leadership/Culture)")
    
    choice = input("Enter choice (1-3): ").strip()
    round_map = {
        "1": "first_round",
        "2": "second_round",
        "3": "final_round"
    }
    round_type = round_map.get(choice, "first_round")
    
    interview_date = input("Enter interview date (e.g., January 15, 2025): ").strip()
    interview_time = input("Enter interview time (e.g., 2:00 PM EST): ").strip()
    interview_link = input("Enter interview link (e.g., Zoom/Meet URL): ").strip()
    
    print("Enter interviewer names (comma-separated): ")
    interviewers_input = input().strip()
    interviewers = [i.strip() for i in interviewers_input.split(',')] if interviewers_input else []
    
    # Add to tracker
    tracker.add_interview_round(candidate_id, round_type, interview_date, 
                               interview_time, interview_link, interviewers)
    
    # Send email
    send_email = input("\nSend interview invitation email? (y/n): ").strip().lower()
    if send_email == 'y':
        try:
            email_service = EmailService()
            if email_service.send_interview_invitation(
                candidate['email'], candidate['name'], interview_date, 
                interview_time, interview_link, candidate['position']
            ):
                print("✓ Interview invitation sent successfully")
        except ValueError as e:
            print(f"✗ Email service not configured: {e}")
    
    print(f"\n✓ {round_type.replace('_', ' ').title()} scheduled for {candidate['name']}")


def complete_interview_round():
    """Complete an interview round with feedback."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nCompleting interview for: {candidate['name']}")
    
    rounds = candidate.get('interview_rounds', [])
    if not rounds:
        print("\n⚠️  No interview rounds scheduled")
        return
    
    print("\nScheduled Interview Rounds:")
    for idx, round_info in enumerate(rounds):
        status = "✓ Completed" if round_info.get('completed') else "⏳ Pending"
        print(f"{idx + 1}. {round_info['round'].replace('_', ' ').title()} - {status}")
    
    round_idx = input("\nEnter round number to complete: ").strip()
    round_idx = int(round_idx) - 1 if round_idx.isdigit() else 0
    
    if round_idx < 0 or round_idx >= len(rounds):
        print("\n⚠️  Invalid round number")
        return
    
    print("\nEnter interview feedback:")
    feedback = input().strip()
    
    rating = input("Enter rating (1-10): ").strip()
    rating = int(rating) if rating.isdigit() else 5
    
    tracker.complete_interview_round(candidate_id, round_idx, feedback, rating)
    
    print(f"\n✓ Interview round completed - Rating: {rating}/10")
    
    # Ask for next steps
    if rating >= 7:
        print("\nStrong performance! Next steps:")
        print("1. Schedule next round")
        print("2. Proceed to reference check")
        print("3. Prepare offer")
    else:
        print("\nBelow expectations. Consider rejection or additional evaluation.")


def initiate_reference_check():
    """Initiate reference check for candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nInitiating reference check for: {candidate['name']}")
    
    print("\nHow many references to check? (typically 2-3): ")
    num_refs = input().strip()
    num_refs = int(num_refs) if num_refs.isdigit() else 2
    
    for i in range(num_refs):
        print(f"\n--- Reference {i + 1} ---")
        name = input("Reference name: ").strip()
        relationship = input("Relationship (e.g., Former Manager, Colleague): ").strip()
        contact = input("Contact (email/phone): ").strip()
        
        tracker.add_reference_check(candidate_id, name, relationship, contact)
        print(f"✓ Reference {i + 1} added")
    
    print(f"\n✓ Reference check initiated for {candidate['name']}")
    print("Remember to contact references and record feedback")


def approve_and_send_offer():
    """Approve offer and send to candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nPreparing offer for: {candidate['name']}")
    print(f"Position: {candidate['position']}")
    
    salary = input("Enter salary (e.g., $80,000 per year): ").strip()
    start_date = input("Enter start date (e.g., February 1, 2025): ").strip()
    benefits = input("Enter benefits summary (optional): ").strip()
    equity = input("Enter equity/stock options (optional): ").strip()
    
    # Set offer details
    tracker.set_offer_details(candidate_id, salary, start_date, benefits, equity)
    
    print("\n✓ Offer approved internally")
    
    # Generate offer letter
    send_now = input("\nGenerate and send offer letter now? (y/n): ").strip().lower()
    if send_now == 'y':
        generator = OfferLetterGenerator()
        offer_path = generator.generate_offer_letter(
            candidate['name'], candidate['position'], salary, start_date, benefits
        )
        
        print(f"✓ Offer letter generated: {offer_path}")
        
        tracker.send_offer(candidate_id)
        
        # Send email
        try:
            email_service = EmailService()
            if email_service.send_offer_letter(
                candidate['email'], candidate['name'], 
                candidate['position'], salary, start_date, offer_path
            ):
                print("✓ Offer letter sent successfully")
        except ValueError as e:
            print(f"✗ Email service not configured: {e}")
    
    print(f"\n✓ Offer process initiated for {candidate['name']}")


def record_offer_response():
    """Record candidate's response to offer."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nRecording offer response for: {candidate['name']}")
    
    print("\nOffer Response:")
    print("1. Accepted")
    print("2. Declined")
    print("3. Negotiating")
    
    choice = input("Enter choice (1-3): ").strip()
    response_map = {
        "1": "accepted",
        "2": "declined",
        "3": "negotiating"
    }
    response = response_map.get(choice, "pending")
    
    notes = input("Enter notes (optional): ").strip()
    
    tracker.record_offer_response(candidate_id, response, notes)
    
    if response == "accepted":
        print("\n🎉 Congratulations! Candidate accepted the offer!")
        print("Next steps: Begin onboarding process")
        
        # Update to hired
        tracker.update_status(candidate_id, CandidateStatus.HIRED, "Offer accepted - Ready for onboarding")
    elif response == "declined":
        print("\n😔 Candidate declined the offer")
        print("Consider reaching out to understand reasons")
    else:
        print("\n💬 Candidate is negotiating")
        print("Schedule a call to discuss terms")
    
    print(f"\n✓ Offer response recorded")


def send_offer():
    """Send offer letter to a candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nPreparing offer for: {candidate['name']}")
    
    salary = input("Enter salary (e.g., $80,000 per year): ").strip()
    start_date = input("Enter start date (e.g., February 1, 2025): ").strip()
    benefits = input("Enter benefits (optional, press Enter to skip): ").strip()
    
    # Generate offer letter
    generator = OfferLetterGenerator()
    offer_path = generator.generate_offer_letter(
        candidate['name'], candidate['position'], salary, start_date, benefits
    )
    
    print(f"\n✓ Offer letter generated: {offer_path}")
    
    # Update status
    tracker.update_status(candidate_id, CandidateStatus.OFFER_SENT, f"Offer sent: {salary}, start {start_date}")
    
    # Send email
    send_email = input("\nSend offer letter via email? (y/n): ").strip().lower()
    if send_email == 'y':
        try:
            email_service = EmailService()
            if email_service.send_offer_letter(
                candidate['email'], candidate['name'], 
                candidate['position'], salary, start_date, offer_path
            ):
                print("✓ Offer letter sent successfully")
            else:
                print("✗ Failed to send email")
        except ValueError as e:
            print(f"✗ Email service not configured: {e}")


def reject_candidate():
    """Reject a candidate with optional feedback."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nRejecting candidate: {candidate['name']}")
    print(f"Current Status: {candidate['status']}")
    
    print("\nRejection Stage:")
    print("1. Resume Screening")
    print("2. Phone Screen")
    print("3. Technical Assessment")
    print("4. Interview")
    print("5. Reference Check")
    print("6. Other")
    
    choice = input("Enter choice (1-6): ").strip()
    stage_map = {
        "1": "Resume Screening",
        "2": "Phone Screen",
        "3": "Technical Assessment",
        "4": "Interview",
        "5": "Reference Check",
        "6": "Other"
    }
    stage = stage_map.get(choice, "Other")
    
    if choice == "6":
        stage = input("Enter stage: ").strip()
    
    reason = input("Enter rejection reason: ").strip()
    feedback = input("Enter personalized feedback for candidate (optional): ").strip()
    
    # Update status with rejection
    tracker.reject_candidate(candidate_id, reason, stage)
    
    # Send email
    send_email = input("\nSend rejection email? (y/n): ").strip().lower()
    if send_email == 'y':
        try:
            email_service = EmailService()
            if email_service.send_rejection_email(
                candidate['email'], candidate['name'], 
                candidate['position'], feedback if feedback else None
            ):
                print("✓ Rejection email sent successfully")
            else:
                print("✗ Failed to send email")
        except ValueError as e:
            print(f"✗ Email service not configured: {e}")
    
    print(f"\n✓ Candidate {candidate['name']} rejected at {stage} stage")


def view_pipeline_summary():
    """View summary of hiring pipeline."""
    tracker = CandidateTracker()
    summary = tracker.get_pipeline_summary()
    
    print("\n" + "=" * 60)
    print("HIRING PIPELINE SUMMARY")
    print("=" * 60)
    
    total = sum(summary.values())
    print(f"\nTotal Candidates: {total}\n")
    
    for status, count in summary.items():
        percentage = (count / total * 100) if total > 0 else 0
        print(f"{status:.<40} {count:>3} ({percentage:>5.1f}%)")


def send_status_update():
    """Send a custom status update to a candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\nSending status update to: {candidate['name']}")
    
    status = input("Enter status message: ").strip()
    message = input("Enter detailed message: ").strip()
    
    try:
        email_service = EmailService()
        if email_service.send_status_update(candidate['email'], candidate['name'], status, message):
            print("✓ Status update sent successfully")
            tracker.add_note(candidate_id, f"Status update sent: {status}")
        else:
            print("✗ Failed to send email")
    except ValueError as e:
        print(f"✗ Email service not configured: {e}")


# ============ NEW AI-POWERED FEATURES ============

def manage_candidate_stage():
    """Manage candidate through stage progression with AI assistance."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print("\n" + "=" * 60)
    print(f"STAGE MANAGEMENT - {candidate['name']}")
    print("=" * 60)
    
    # Get stage info
    stage_info = tracker.get_stage_info(candidate_id)
    
    print(f"\n📍 Current Stage: {stage_info['stage_name']}")
    print(f"📊 Status: {stage_info['current_status']}")
    print(f"✅ Can Reject: {'Yes' if stage_info['can_reject'] else 'No'}")
    
    print(f"\n🎯 Next Possible Stages:")
    for idx, next_stage in enumerate(stage_info['next_stages'], 1):
        print(f"  {idx}. {next_stage}")
    
    print(f"\n📝 Required Response Fields:")
    for field in stage_info['response_fields']:
        print(f"  • {field.replace('_', ' ').title()}")
    
    print("\n" + "=" * 60)
    print("ACTIONS:")
    print("1. Fill Stage Response & Move to Next Stage")
    print("2. Get AI Recommendation for Current Stage")
    print("3. Reject Candidate")
    print("4. Back to Main Menu")
    print("=" * 60)
    
    action = input("\nEnter choice (1-4): ").strip()
    
    if action == '1':
        # Fill response and move
        response_data = {}
        print("\n📝 Fill Stage Response:")
        for field in stage_info['response_fields']:
            value = input(f"  {field.replace('_', ' ').title()}: ").strip()
            if value:
                response_data[field] = value
        
        if response_data:
            tracker.fill_stage_response(candidate_id, response_data)
            print("✓ Response saved")
        
        # Choose next stage
        if stage_info['next_stages']:
            print("\n🎯 Select Next Stage:")
            for idx, next_stage in enumerate(stage_info['next_stages'], 1):
                print(f"  {idx}. {next_stage}")
            
            choice = input("\nEnter choice: ").strip()
            try:
                stage_idx = int(choice) - 1
                if 0 <= stage_idx < len(stage_info['next_stages']):
                    next_status = stage_info['next_stages'][stage_idx]
                    notes = input("Enter notes (optional): ").strip()
                    tracker.move_to_next_stage(candidate_id, next_status, notes)
                    print(f"\n✅ Candidate moved to: {next_status}")
                else:
                    print("Invalid choice")
            except (ValueError, IndexError):
                print("Invalid input")
    
    elif action == '2':
        # Get AI recommendation
        get_ai_stage_recommendation(candidate_id, candidate, stage_info)
    
    elif action == '3':
        # Reject
        if stage_info['can_reject']:
            reason = input("\nEnter rejection reason: ").strip()
            stage = candidate['status']
            tracker.reject_candidate(candidate_id, reason, stage)
            print(f"✅ Candidate rejected at {stage} stage")
        else:
            print("⚠️  Cannot reject at this stage")


def get_ai_stage_recommendation(candidate_id, candidate, stage_info):
    """Get AI recommendation based on current stage."""
    try:
        assistant = AIHiringAssistant()
        status = stage_info['current_status']
        
        print("\n🤖 Getting AI recommendation...")
        
        if 'Applied' in status or 'Resume' in status:
            job_desc = input("Enter job description (or press Enter to skip): ").strip()
            rec = assistant.ai_screening_recommendation(candidate, job_desc or "")
            print("\n" + "=" * 60)
            print("AI SCREENING RECOMMENDATION")
            print("=" * 60)
            print(f"Decision: {rec.get('decision', 'N/A')} ({rec.get('confidence', 0)}% confidence)")
            print(f"Suggested Next Step: {rec.get('suggested_next_step', 'N/A')}")
            print(f"\nRationale: {rec.get('rationale', 'N/A')}")
            print(f"\nStrengths: {', '.join(rec.get('key_strengths', []))}")
            if rec.get('key_concerns'):
                print(f"Concerns: {', '.join(rec.get('key_concerns', []))}")
        
        elif 'Phone Screen' in status and 'Completed' not in status:
            questions = assistant.ai_phone_screen_questions(candidate)
            print("\n" + "=" * 60)
            print("AI PHONE SCREEN QUESTIONS")
            print("=" * 60)
            for idx, q in enumerate(questions, 1):
                print(f"\n{idx}. {q.get('question', 'N/A')}")
                print(f"   Purpose: {q.get('purpose', 'N/A')}")
        
        elif 'Assessment' in status:
            assessment = assistant.ai_assessment_design(candidate, candidate['position'])
            print("\n" + "=" * 60)
            print("AI ASSESSMENT DESIGN")
            print("=" * 60)
            print(f"Type: {assessment.get('assessment_type', 'N/A')}")
            print(f"Difficulty: {assessment.get('difficulty_level', 'N/A')}")
            print(f"Time: {assessment.get('estimated_time', 'N/A')}")
            print(f"Passing Score: {assessment.get('passing_score', 70)}%")
            print(f"\nTopics: {', '.join(assessment.get('topics_to_cover', []))}")
        
        elif 'Interview' in status:
            questions = assistant.ai_interview_questions_generator(candidate, 'first_round')
            print("\n" + "=" * 60)
            print("AI INTERVIEW QUESTIONS")
            print("=" * 60)
            for idx, q in enumerate(questions[:5], 1):
                print(f"\n{idx}. {q.get('question', 'N/A')}")
                print(f"   Type: {q.get('type', 'N/A')} | Difficulty: {q.get('difficulty', 'N/A')}")
        
        elif 'Offer' in status:
            rec = assistant.ai_offer_recommendation(candidate)
            print("\n" + "=" * 60)
            print("AI OFFER RECOMMENDATION")
            print("=" * 60)
            print(f"Recommended Salary: ${rec.get('recommended_salary', 0):,}")
            print(f"Range: ${rec.get('salary_range', {}).get('min', 0):,} - ${rec.get('salary_range', {}).get('max', 0):,}")
            print(f"Equity: {rec.get('equity_recommendation', 'N/A')}")
            print(f"Sign-on Bonus: ${rec.get('sign_on_bonus', 0):,}")
            print(f"\nRationale: {rec.get('rationale', 'N/A')}")
        
        else:
            print("⚠️  No AI recommendation available for this stage")
        
        print("\n" + "=" * 60)
        input("\nPress Enter to continue...")
        
    except Exception as e:
        print(f"\n❌ Error getting AI recommendation: {e}")


def ai_screening_recommendation():
    """Get AI screening recommendation for a candidate."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\n🤖 Getting AI screening recommendation for: {candidate['name']}")
    
    job_desc = input("Enter job description (or press Enter to use position): ").strip()
    
    try:
        assistant = AIHiringAssistant()
        rec = assistant.ai_screening_recommendation(candidate, job_desc or "")
        
        print("\n" + "=" * 60)
        print("AI SCREENING RECOMMENDATION")
        print("=" * 60)
        print(f"Decision: {rec.get('decision', 'N/A')} ({rec.get('confidence', 0)}% confidence)")
        print(f"Suggested Next Step: {rec.get('suggested_next_step', 'N/A')}")
        print(f"\nRationale:")
        print(f"  {rec.get('rationale', 'N/A')}")
        print(f"\nKey Strengths:")
        for strength in rec.get('key_strengths', []):
            print(f"  ✓ {strength}")
        if rec.get('key_concerns'):
            print(f"\nKey Concerns:")
            for concern in rec.get('key_concerns', []):
                print(f"  ⚠ {concern}")
        print(f"\nScreening Notes:")
        print(f"  {rec.get('screening_notes', 'N/A')}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")


def ai_phone_screen_questions():
    """Generate AI phone screen questions."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\n🤖 Generating AI phone screen questions for: {candidate['name']}")
    
    try:
        assistant = AIHiringAssistant()
        questions = assistant.ai_phone_screen_questions(candidate)
        
        print("\n" + "=" * 60)
        print("AI PHONE SCREEN QUESTIONS")
        print("=" * 60)
        for idx, q in enumerate(questions, 1):
            print(f"\n{idx}. {q.get('question', 'N/A')}")
            print(f"   Purpose: {q.get('purpose', 'N/A')}")
        print("\n" + "=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")


def ai_assessment_design():
    """Design AI-powered assessment."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\n🤖 Designing AI assessment for: {candidate['name']}")
    
    try:
        assistant = AIHiringAssistant()
        assessment = assistant.ai_assessment_design(candidate, candidate['position'])
        
        print("\n" + "=" * 60)
        print("AI ASSESSMENT DESIGN")
        print("=" * 60)
        print(f"Type: {assessment.get('assessment_type', 'N/A')}")
        print(f"Difficulty Level: {assessment.get('difficulty_level', 'N/A')}")
        print(f"Estimated Time: {assessment.get('estimated_time', 'N/A')}")
        print(f"Passing Score: {assessment.get('passing_score', 70)}%")
        print(f"Platform: {assessment.get('platform_recommendation', 'N/A')}")
        
        print(f"\nTopics to Cover:")
        for topic in assessment.get('topics_to_cover', []):
            print(f"  • {topic}")
        
        print(f"\nSuggested Problems:")
        for idx, problem in enumerate(assessment.get('suggested_problems', []), 1):
            print(f"  {idx}. {problem.get('title', 'N/A')}")
            print(f"     {problem.get('description', 'N/A')}")
            print(f"     Skills: {', '.join(problem.get('skills_tested', []))}")
        
        print(f"\nEvaluation Criteria:")
        for criterion in assessment.get('evaluation_criteria', []):
            print(f"  • {criterion}")
        
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")


def ai_interview_questions():
    """Generate AI interview questions."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\n🤖 Generating AI interview questions for: {candidate['name']}")
    
    print("\nRound Type:")
    print("1. First Round")
    print("2. Second Round")
    print("3. Final Round")
    
    choice = input("Enter choice (1-3): ").strip()
    round_map = {"1": "first_round", "2": "second_round", "3": "final_round"}
    round_type = round_map.get(choice, "first_round")
    
    try:
        assistant = AIHiringAssistant()
        questions = assistant.ai_interview_questions_generator(candidate, round_type)
        
        print("\n" + "=" * 60)
        print(f"AI INTERVIEW QUESTIONS - {round_type.replace('_', ' ').title()}")
        print("=" * 60)
        for idx, q in enumerate(questions, 1):
            print(f"\n{idx}. {q.get('question', 'N/A')}")
            print(f"   Type: {q.get('type', 'N/A')} | Difficulty: {q.get('difficulty', 'N/A')}")
            print(f"   Expected Points: {', '.join(q.get('expected_answer_points', []))}")
            if q.get('follow_up'):
                print(f"   Follow-up: {q.get('follow_up', 'N/A')}")
        print("\n" + "=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")


def ai_offer_recommendation():
    """Get AI offer recommendation."""
    candidate_id = input("\nEnter candidate ID: ").strip()
    
    tracker = CandidateTracker()
    candidate = tracker.get_candidate(candidate_id)
    
    if not candidate:
        print(f"\n⚠️  Candidate {candidate_id} not found")
        return
    
    print(f"\n🤖 Getting AI offer recommendation for: {candidate['name']}")
    
    try:
        assistant = AIHiringAssistant()
        rec = assistant.ai_offer_recommendation(candidate)
        
        print("\n" + "=" * 60)
        print("AI OFFER RECOMMENDATION")
        print("=" * 60)
        print(f"Recommended Salary: ${rec.get('recommended_salary', 0):,}")
        print(f"Salary Range: ${rec.get('salary_range', {}).get('min', 0):,} - ${rec.get('salary_range', {}).get('max', 0):,}")
        print(f"Equity: {rec.get('equity_recommendation', 'N/A')}")
        print(f"Sign-on Bonus: ${rec.get('sign_on_bonus', 0):,}")
        print(f"Start Date: {rec.get('start_date_recommendation', 'N/A')}")
        
        print(f"\nRationale:")
        print(f"  {rec.get('rationale', 'N/A')}")
        
        print(f"\nBenefits Highlights:")
        for benefit in rec.get('benefits_highlights', []):
            print(f"  • {benefit}")
        
        print(f"\nCompetitive Analysis:")
        print(f"  {rec.get('competitive_analysis', 'N/A')}")
        
        print(f"\nNegotiation Room: {rec.get('negotiation_room', 'N/A')}")
        print(f"Retention Risk: {rec.get('retention_risk', 'N/A')}")
        
        print("=" * 60)
        
        # Ask if they want to use this recommendation
        use_rec = input("\nUse this recommendation to create offer? (y/n): ").strip().lower()
        if use_rec == 'y':
            salary = f"${rec.get('recommended_salary', 0):,} per year"
            start_date = input("Enter start date (e.g., February 1, 2025): ").strip()
            benefits = ", ".join(rec.get('benefits_highlights', []))
            equity = rec.get('equity_recommendation', '')
            
            tracker.set_offer_details(candidate_id, salary, start_date, benefits, equity)
            print("✓ Offer details saved")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")


def main():
    """Main function to run the hiring manager."""
    load_dotenv()
    
    print("\n" + "=" * 60)
    print("╔═══════════════════════════════════════════════════════════╗")
    print("║         COMPLETE HIRING AGENT                            ║")
    print("║         Powered by Gemini AI                             ║")
    print("╚═══════════════════════════════════════════════════════════╝")
    print("=" * 60)
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-22): ").strip()
        
        # Candidate Management
        if choice == '1':
            screen_candidates()
        elif choice == '2':
            view_all_candidates()
        elif choice == '3':
            view_candidates_by_status()
        elif choice == '4':
            manage_candidate_stage()
        
        # AI-Powered Features
        elif choice == '5':
            ai_screening_recommendation()
        elif choice == '6':
            ai_phone_screen_questions()
        elif choice == '7':
            ai_assessment_design()
        elif choice == '8':
            ai_interview_questions()
        elif choice == '9':
            ai_offer_recommendation()
        
        # Stage Actions
        elif choice == '10':
            schedule_phone_screen()
        elif choice == '11':
            complete_phone_screen()
        elif choice == '12':
            send_assessment()
        elif choice == '13':
            record_assessment_results()
        elif choice == '14':
            schedule_interview_round()
        elif choice == '15':
            complete_interview_round()
        elif choice == '16':
            initiate_reference_check()
        elif choice == '17':
            approve_and_send_offer()
        elif choice == '18':
            record_offer_response()
        elif choice == '19':
            reject_candidate()
        
        # Reporting
        elif choice == '20':
            view_pipeline_summary()
        elif choice == '21':
            send_status_update()
        elif choice == '22':
            print("\n" + "=" * 60)
            print("Thank you for using the AI-Powered Hiring Manager!")
            print("=" * 60)
            break
        else:
            print("\n⚠️  Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
