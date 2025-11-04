"""AI-powered hiring assistant with autonomous decision support."""
import google.generativeai as genai
import os
import json
import re
from typing import Dict, List, Any, Optional
from datetime import datetime


class AIHiringAssistant:
    """Autonomous AI assistant for hiring decisions and candidate management."""
    
    def __init__(self, api_key: str | None = None):
        """Initialize AI hiring assistant."""
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
    
    def _clean_json_response(self, text: str) -> str:
        """Clean JSON from response."""
        text = text.strip()
        if "```json" in text:
            text = re.split(r'```json\s*', text)[1]
            text = re.split(r'```', text)[0].strip()
        elif "```" in text:
            parts = re.split(r'```', text)
            if len(parts) > 1:
                text = parts[1].strip()
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        if json_match:
            text = json_match.group()
        return text
    
    def analyze_interview_feedback(self, candidate_data: Dict[str, Any], 
                                   interview_notes: str) -> Dict[str, Any]:
        """Analyze interview feedback and provide hiring recommendation."""
        prompt = f"""As an expert hiring manager, analyze this interview feedback and provide a comprehensive assessment.

Candidate Profile:
- Name: {candidate_data.get('name', 'Unknown')}
- Position: {candidate_data.get('position', 'Unknown')}
- Resume Match Score: {candidate_data.get('match_score', 0)}/100
- Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', []))}

Interview Notes:
{interview_notes}

Provide a detailed analysis in JSON format:
{{
    "overall_assessment": "Strong/Good/Average/Weak candidate",
    "recommendation": "Strongly Recommend/Recommend/Consider/Do Not Recommend",
    "confidence_score": 85,
    "strengths": ["strength 1", "strength 2", "strength 3"],
    "concerns": ["concern 1", "concern 2"],
    "technical_competency": "Excellent/Good/Average/Below Average",
    "cultural_fit": "Excellent/Good/Average/Below Average",
    "communication_skills": "Excellent/Good/Average/Below Average",
    "next_steps": "Specific recommendation for next action",
    "suggested_salary_range": "$XX,XXX - $XX,XXX based on performance",
    "key_insights": "2-3 sentence summary of key takeaways"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {
                "overall_assessment": "Unable to analyze",
                "recommendation": "Manual review required",
                "error": str(e)
            }
    
    def generate_personalized_email(self, candidate_data: Dict[str, Any], 
                                   email_type: str, context: Dict[str, Any] = None) -> str:
        """Generate personalized email for candidate.
        
        Args:
            candidate_data: Candidate information
            email_type: 'rejection', 'interview_invite', 'offer', 'follow_up', 'status_update'
            context: Additional context (interview_date, salary, feedback, etc.)
        """
        context = context or {}
        company_name = os.getenv("COMPANY_NAME", "Our Company")
        
        prompt = f"""Generate a professional, personalized email for a candidate.

Candidate: {candidate_data.get('name', 'Candidate')}
Position: {candidate_data.get('position', 'Position')}
Email Type: {email_type}
Context: {json.dumps(context)}

Requirements:
- Professional and warm tone
- Personalized based on candidate's background
- Clear and concise
- Include specific details from context
- Company name: {company_name}

Return ONLY the email body in HTML format (no subject line, no JSON wrapper)."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"<p>Dear {candidate_data.get('name', 'Candidate')},</p><p>Error generating email: {str(e)}</p>"
    
    def suggest_salary_range(self, candidate_data: Dict[str, Any], 
                           position: str, location: str = "US") -> Dict[str, Any]:
        """AI-powered salary recommendation based on candidate profile."""
        prompt = f"""As a compensation expert, suggest a fair salary range for this candidate.

Candidate Profile:
- Position: {position}
- Experience: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years
- Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:10])}
- Education: {json.dumps(candidate_data.get('resume_data', {}).get('education', []))}
- Match Score: {candidate_data.get('match_score', 0)}/100
- Location: {location}

Provide salary recommendation in JSON:
{{
    "min_salary": 80000,
    "max_salary": 100000,
    "recommended_salary": 90000,
    "currency": "USD",
    "rationale": "Explanation of salary recommendation",
    "market_comparison": "Above/At/Below market rate",
    "factors": ["factor 1", "factor 2", "factor 3"]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {
                "min_salary": 0,
                "max_salary": 0,
                "recommended_salary": 0,
                "error": str(e)
            }
    
    def compare_candidates(self, candidates: List[Dict[str, Any]], 
                          position: str, criteria: str = "") -> Dict[str, Any]:
        """Compare multiple candidates and provide ranking recommendation."""
        if len(candidates) < 2:
            return {"error": "Need at least 2 candidates to compare"}
        
        candidates_summary = []
        for c in candidates[:5]:  # Limit to 5 candidates
            candidates_summary.append({
                "name": c.get('name', 'Unknown'),
                "match_score": c.get('match_score', 0),
                "experience": c.get('resume_data', {}).get('experience_years', 0),
                "skills": c.get('resume_data', {}).get('candidate_skills', [])[:5],
                "status": c.get('status', 'Unknown')
            })
        
        prompt = f"""As a hiring expert, compare these candidates for the {position} position.

Candidates:
{json.dumps(candidates_summary, indent=2)}

Additional Criteria: {criteria if criteria else "Standard evaluation"}

Provide comprehensive comparison in JSON:
{{
    "recommended_candidate": "Name of top candidate",
    "ranking": ["candidate1", "candidate2", "candidate3"],
    "comparison_matrix": {{
        "candidate1": {{"technical": 9, "experience": 8, "cultural_fit": 7, "overall": 8}},
        "candidate2": {{"technical": 7, "experience": 9, "cultural_fit": 8, "overall": 8}}
    }},
    "key_differentiators": ["What sets top candidate apart"],
    "decision_rationale": "Detailed explanation of recommendation",
    "risk_assessment": "Any concerns or risks to consider"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"error": str(e)}
    
    def generate_interview_followup_questions(self, candidate_data: Dict[str, Any],
                                             previous_answers: str) -> List[str]:
        """Generate dynamic follow-up questions based on candidate's answers."""
        prompt = f"""Based on the candidate's interview responses, generate 3-5 insightful follow-up questions.

Candidate: {candidate_data.get('name', 'Candidate')}
Position: {candidate_data.get('position', 'Position')}

Previous Answers/Discussion:
{previous_answers}

Generate probing follow-up questions that:
- Dig deeper into their responses
- Clarify ambiguous points
- Test depth of knowledge
- Assess problem-solving approach

Return JSON:
{{
    "questions": ["Question 1", "Question 2", "Question 3"]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            result = json.loads(cleaned)
            return result.get('questions', [])
        except Exception:
            return ["Can you elaborate on that?", "What was your specific role?", "What challenges did you face?"]
    
    def suggest_best_candidates_for_position(self, all_candidates: List[Dict[str, Any]],
                                            job_description: str, 
                                            position: str, limit: int = 5) -> List[Dict[str, Any]]:
        """AI-powered candidate matching for a new position."""
        candidates_summary = []
        for c in all_candidates:
            candidates_summary.append({
                "id": c.get('id', ''),
                "name": c.get('name', 'Unknown'),
                "current_position": c.get('position', ''),
                "match_score": c.get('match_score', 0),
                "experience": c.get('resume_data', {}).get('experience_years', 0),
                "skills": c.get('resume_data', {}).get('candidate_skills', [])[:8],
                "status": c.get('status', 'Unknown')
            })
        
        prompt = f"""Analyze these candidates and identify the best matches for this new position.

New Position: {position}
Job Description: {job_description[:500]}...

Available Candidates:
{json.dumps(candidates_summary, indent=2)}

Identify top {limit} candidates and provide JSON:
{{
    "top_candidates": [
        {{
            "candidate_id": "id",
            "name": "Name",
            "match_score": 85,
            "match_rationale": "Why they're a good fit",
            "transferable_skills": ["skill1", "skill2"],
            "gaps": ["What they might need to learn"]
        }}
    ],
    "overall_assessment": "Summary of candidate pool quality"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            result = json.loads(cleaned)
            return result.get('top_candidates', [])
        except Exception as e:
            return [{"error": str(e)}]
    
    def generate_rejection_feedback(self, candidate_data: Dict[str, Any],
                                   reason: str = "") -> str:
        """Generate constructive, personalized rejection feedback."""
        prompt = f"""Generate constructive, encouraging feedback for a rejected candidate.

Candidate: {candidate_data.get('name', 'Candidate')}
Position: {candidate_data.get('position', 'Position')}
Match Score: {candidate_data.get('match_score', 0)}/100
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:5])}
Reason: {reason if reason else "Other candidates were better fit"}

Generate 2-3 sentences of:
- Honest but kind feedback
- Specific areas for improvement
- Encouragement for future applications

Return only the feedback text (no JSON, no extra formatting)."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception:
            return "Thank you for your interest. We encourage you to apply for future opportunities that match your skills."
    
    def analyze_hiring_pipeline(self, pipeline_data: Dict[str, int],
                               candidates: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze hiring pipeline and provide insights."""
        prompt = f"""Analyze this hiring pipeline and provide actionable insights.

Pipeline Status:
{json.dumps(pipeline_data, indent=2)}

Total Candidates: {len(candidates)}
Average Match Score: {sum(c.get('match_score', 0) for c in candidates) / len(candidates) if candidates else 0:.1f}

Provide analysis in JSON:
{{
    "pipeline_health": "Healthy/Needs Attention/Critical",
    "bottlenecks": ["Identified bottlenecks"],
    "recommendations": ["Action items to improve"],
    "conversion_insights": "Analysis of conversion rates",
    "time_to_hire_estimate": "Estimated days",
    "quality_assessment": "Assessment of candidate quality"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"error": str(e)}
    
    def suggest_interview_improvements(self, interview_history: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze past interviews and suggest improvements."""
        prompt = f"""Analyze these interview outcomes and suggest improvements to the interview process.

Interview History:
{json.dumps(interview_history[:10], indent=2)}

Provide suggestions in JSON:
{{
    "success_patterns": ["What worked well"],
    "failure_patterns": ["What didn't work"],
    "question_effectiveness": "Assessment of current questions",
    "suggested_improvements": ["Specific improvements"],
    "bias_detection": "Any potential biases detected",
    "process_optimization": "How to streamline the process"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"error": str(e)}
    
    # ============ STAGE-SPECIFIC AI ASSISTANCE ============
    
    def ai_screening_recommendation(self, candidate_data: Dict[str, Any], 
                                    job_description: str) -> Dict[str, Any]:
        """AI recommendation for screening stage."""
        prompt = f"""As a hiring expert, provide a screening recommendation for this candidate.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Match Score: {candidate_data.get('match_score', 0)}/100
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', []))}
Experience: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years

Job Requirements:
{job_description[:500]}

Provide screening recommendation in JSON:
{{
    "decision": "Pass/Reject/Review",
    "confidence": 85,
    "rationale": "Detailed explanation",
    "key_strengths": ["strength 1", "strength 2"],
    "key_concerns": ["concern 1", "concern 2"],
    "suggested_next_step": "Phone Screen/Technical Assessment/Direct Interview",
    "screening_notes": "Notes for hiring manager"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"decision": "Review", "error": str(e)}
    
    def ai_phone_screen_questions(self, candidate_data: Dict[str, Any]) -> List[str]:
        """Generate AI-powered phone screen questions."""
        prompt = f"""Generate 5-7 targeted phone screen questions for this candidate.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:10])}
Experience: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years

Questions should:
- Verify resume claims
- Assess communication skills
- Gauge interest and motivation
- Screen for basic qualifications
- Be answerable in 2-3 minutes each

Return JSON:
{{
    "questions": [
        {{"question": "Question text", "purpose": "What this assesses"}},
        ...
    ]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            result = json.loads(cleaned)
            return result.get('questions', [])
        except Exception:
            return [
                {"question": "Tell me about your experience with the key technologies for this role.", "purpose": "Technical background"},
                {"question": "What interests you about this position?", "purpose": "Motivation"},
                {"question": "What are your salary expectations?", "purpose": "Alignment"}
            ]
    
    def ai_phone_screen_analysis(self, candidate_data: Dict[str, Any], 
                                 notes: str) -> Dict[str, Any]:
        """Analyze phone screen notes and provide recommendation."""
        prompt = f"""Analyze this phone screen and provide a recommendation.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Match Score: {candidate_data.get('match_score', 0)}/100

Phone Screen Notes:
{notes}

Provide analysis in JSON:
{{
    "recommendation": "Proceed to Assessment/Proceed to Interview/Reject/On Hold",
    "confidence": 85,
    "communication_rating": 8,
    "technical_fit_rating": 7,
    "motivation_rating": 9,
    "key_insights": ["insight 1", "insight 2"],
    "red_flags": ["flag 1"] or [],
    "suggested_next_step": "Specific recommendation",
    "summary": "2-3 sentence summary"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"recommendation": "Manual Review", "error": str(e)}
    
    def ai_assessment_design(self, candidate_data: Dict[str, Any], 
                            position: str) -> Dict[str, Any]:
        """Design a customized technical assessment."""
        prompt = f"""Design a technical assessment for this candidate.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {position}
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:10])}
Experience Level: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years

Design assessment in JSON:
{{
    "assessment_type": "Coding Challenge/System Design/Take-Home Project/Skills Test",
    "difficulty_level": "Junior/Mid/Senior",
    "estimated_time": "2 hours",
    "topics_to_cover": ["topic 1", "topic 2"],
    "suggested_problems": [
        {{"title": "Problem 1", "description": "Brief description", "skills_tested": ["skill1"]}}
    ],
    "evaluation_criteria": ["criterion 1", "criterion 2"],
    "passing_score": 70,
    "platform_recommendation": "HackerRank/LeetCode/Custom"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"assessment_type": "Standard Assessment", "error": str(e)}
    
    def ai_assessment_evaluation(self, candidate_data: Dict[str, Any],
                                 score: int, notes: str) -> Dict[str, Any]:
        """Evaluate assessment results with AI insights."""
        prompt = f"""Evaluate this technical assessment result.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Assessment Score: {score}/100

Assessment Notes:
{notes}

Provide evaluation in JSON:
{{
    "pass_fail": "Pass/Fail",
    "performance_level": "Excellent/Good/Average/Below Average",
    "strengths_demonstrated": ["strength 1", "strength 2"],
    "weaknesses_identified": ["weakness 1", "weakness 2"],
    "interview_focus_areas": ["area 1", "area 2"],
    "recommendation": "Proceed to Interview/Additional Assessment/Reject",
    "confidence": 85,
    "summary": "Brief summary of performance"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"pass_fail": "Manual Review", "error": str(e)}
    
    def ai_interview_questions_generator(self, candidate_data: Dict[str, Any],
                                        round_type: str) -> List[Dict[str, str]]:
        """Generate customized interview questions based on round type."""
        # Convert dict_keys to list for JSON serialization
        previous_stages = []
        if 'stage_responses' in candidate_data:
            previous_stages = list(candidate_data['stage_responses'].keys())
        
        prompt = f"""Generate interview questions for this candidate.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Round Type: {round_type}
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:10])}
Previous Stages: {json.dumps(previous_stages)}

Generate 8-10 questions appropriate for {round_type} in JSON:
{{
    "questions": [
        {{
            "question": "Question text",
            "type": "Technical/Behavioral/Situational/Problem-Solving",
            "difficulty": "Easy/Medium/Hard",
            "expected_answer_points": ["point 1", "point 2"],
            "follow_up": "Potential follow-up question"
        }}
    ]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            result = json.loads(cleaned)
            return result.get('questions', [])
        except Exception:
            return [{"question": "Tell me about a challenging project you worked on.", "type": "Behavioral"}]
    
    def ai_interview_evaluation(self, candidate_data: Dict[str, Any],
                               feedback: str, rating: int) -> Dict[str, Any]:
        """Evaluate interview performance with AI analysis."""
        prompt = f"""Analyze this interview performance.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Rating: {rating}/10

Interview Feedback:
{feedback}

Provide comprehensive evaluation in JSON:
{{
    "overall_assessment": "Strong Hire/Hire/Maybe/No Hire",
    "technical_score": 8,
    "communication_score": 9,
    "problem_solving_score": 7,
    "cultural_fit_score": 8,
    "strengths": ["strength 1", "strength 2"],
    "concerns": ["concern 1"] or [],
    "recommendation": "Move to Next Round/Make Offer/Reject/Additional Interview",
    "confidence": 85,
    "key_insights": "2-3 sentence summary",
    "suggested_role_level": "Junior/Mid/Senior/Lead"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"overall_assessment": "Manual Review", "error": str(e)}
    
    def ai_reference_check_questions(self, candidate_data: Dict[str, Any]) -> List[str]:
        """Generate targeted reference check questions."""
        prompt = f"""Generate reference check questions for this candidate.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:5])}

Generate 6-8 reference check questions in JSON:
{{
    "questions": [
        {{"question": "Question text", "purpose": "What this reveals"}},
        ...
    ]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            result = json.loads(cleaned)
            return result.get('questions', [])
        except Exception:
            return [
                {"question": "How would you describe the candidate's work quality?", "purpose": "Performance"},
                {"question": "What are their key strengths?", "purpose": "Strengths"},
                {"question": "Would you rehire them?", "purpose": "Overall fit"}
            ]
    
    def ai_offer_recommendation(self, candidate_data: Dict[str, Any],
                               market_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Generate AI-powered offer recommendation."""
        prompt = f"""Recommend an offer package for this candidate.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Match Score: {candidate_data.get('match_score', 0)}/100
Experience: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:10])}
Interview Performance: {json.dumps(candidate_data.get('interview_rounds', [])[-1] if candidate_data.get('interview_rounds') else {})}

Market Data: {json.dumps(market_data) if market_data else "Not provided"}

Provide offer recommendation in JSON:
{{
    "recommended_salary": 95000,
    "salary_range": {{"min": 85000, "max": 105000}},
    "equity_recommendation": "0.1% - 0.3%",
    "sign_on_bonus": 10000,
    "benefits_highlights": ["benefit 1", "benefit 2"],
    "start_date_recommendation": "2-4 weeks",
    "rationale": "Explanation of offer structure",
    "negotiation_room": "10-15%",
    "competitive_analysis": "How this compares to market",
    "retention_risk": "Low/Medium/High"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"recommended_salary": 0, "error": str(e)}
    
    def ai_negotiation_strategy(self, candidate_data: Dict[str, Any],
                               candidate_counter: str) -> Dict[str, Any]:
        """Provide negotiation strategy based on candidate's counter-offer."""
        prompt = f"""Provide negotiation strategy for this situation.

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Original Offer: {candidate_data.get('offer_details', {}).get('salary', 'Unknown')}

Candidate's Counter:
{candidate_counter}

Provide strategy in JSON:
{{
    "recommendation": "Accept/Counter/Hold Firm/Decline",
    "suggested_response": "Specific response strategy",
    "counter_offer_amount": 98000,
    "non_monetary_options": ["option 1", "option 2"],
    "risk_assessment": "Risk of losing candidate",
    "market_justification": "Is their ask reasonable?",
    "talking_points": ["point 1", "point 2"],
    "walk_away_threshold": "When to decline"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            return json.loads(cleaned)
        except Exception as e:
            return {"recommendation": "Manual Review", "error": str(e)}
