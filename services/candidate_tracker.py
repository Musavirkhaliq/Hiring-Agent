"""Candidate tracking system for managing hiring pipeline."""
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any
from enum import Enum


class CandidateStatus(Enum):
    """Enum for candidate status in hiring pipeline - matches real hiring flow."""
    # Initial Stage
    APPLIED = "Applied"
    
    # Screening Stages
    RESUME_REVIEW = "Resume Review"
    SCREENING_PASSED = "Screening Passed"
    SCREENING_REJECTED = "Screening Rejected"
    
    # Phone/Initial Contact
    PHONE_SCREEN_SCHEDULED = "Phone Screen Scheduled"
    PHONE_SCREEN_COMPLETED = "Phone Screen Completed"
    
    # Assessment Stage
    ASSESSMENT_SENT = "Assessment Sent"
    ASSESSMENT_COMPLETED = "Assessment Completed"
    ASSESSMENT_PASSED = "Assessment Passed"
    ASSESSMENT_FAILED = "Assessment Failed"
    
    # Interview Stages
    INTERVIEW_SCHEDULED = "Interview Scheduled"
    FIRST_ROUND_COMPLETED = "First Round Completed"
    SECOND_ROUND_SCHEDULED = "Second Round Scheduled"
    SECOND_ROUND_COMPLETED = "Second Round Completed"
    FINAL_ROUND_SCHEDULED = "Final Round Scheduled"
    FINAL_ROUND_COMPLETED = "Final Round Completed"
    
    # Post-Interview
    REFERENCE_CHECK = "Reference Check"
    BACKGROUND_CHECK = "Background Check"
    
    # Decision Stage
    OFFER_APPROVED = "Offer Approved"
    OFFER_SENT = "Offer Sent"
    OFFER_ACCEPTED = "Offer Accepted"
    OFFER_DECLINED = "Offer Declined"
    NEGOTIATING = "Negotiating"
    
    # Final Stages
    HIRED = "Hired"
    ONBOARDING = "Onboarding"
    
    # Rejection/Withdrawal
    REJECTED = "Rejected"
    WITHDRAWN = "Withdrawn"
    ON_HOLD = "On Hold"


class CandidateTracker:
    """Track candidates through the hiring pipeline."""
    
    def __init__(self, db_path: str = "candidates_db.json"):
        """Initialize candidate tracker with database file."""
        self.db_path = db_path
        self.candidates = self._load_database()
    
    def _load_database(self) -> Dict[str, Any]:
        """Load candidate database from JSON file."""
        if os.path.exists(self.db_path):
            try:
                with open(self.db_path, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return {}
        return {}
    
    def _save_database(self):
        """Save candidate database to JSON file."""
        with open(self.db_path, 'w') as f:
            json.dump(self.candidates, f, indent=2)
    
    def add_candidate(self, candidate_name: str, email: str, filename: str, 
                     match_score: int, position: str, resume_data: Dict[str, Any], phone: str = None) -> str:
        """Add a new candidate to the tracking system."""
        candidate_id = f"{candidate_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        self.candidates[candidate_id] = {
            "id": candidate_id,
            "name": candidate_name,
            "email": email,
            "phone": phone,
            "location": resume_data.get("location"),
            "linkedin": resume_data.get("linkedin"),
            "filename": filename,
            "position": position,
            "match_score": match_score,
            "status": CandidateStatus.APPLIED.value,
            "resume_data": resume_data,
            "timeline": [
                {
                    "status": CandidateStatus.APPLIED.value,
                    "timestamp": datetime.now().isoformat(),
                    "notes": "Application received"
                }
            ],
            "interview_rounds": [],
            "assessment_results": {},
            "reference_checks": [],
            "phone_screen": {},
            "notes": [],
            "rejection_reason": None,
            "offer_details": {}
        }
        
        self._save_database()
        return candidate_id
    
    def update_status(self, candidate_id: str, new_status: CandidateStatus, notes: str = ""):
        """Update candidate status in the pipeline."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["status"] = new_status.value
        self.candidates[candidate_id]["timeline"].append({
            "status": new_status.value,
            "timestamp": datetime.now().isoformat(),
            "notes": notes
        })
        
        self._save_database()
    
    def add_interview_round(self, candidate_id: str, round_type: str, interview_date: str, 
                           interview_time: str, interview_link: str, interviewers: List[str] = None):
        """Add interview round details (supports multiple rounds)."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        interview_round = {
            "round": round_type,  # "phone_screen", "first_round", "second_round", "final_round"
            "date": interview_date,
            "time": interview_time,
            "link": interview_link,
            "interviewers": interviewers or [],
            "scheduled_at": datetime.now().isoformat(),
            "completed": False,
            "feedback": None,
            "rating": None
        }
        
        self.candidates[candidate_id]["interview_rounds"].append(interview_round)
        
        # Update status based on round type
        status_map = {
            "phone_screen": CandidateStatus.PHONE_SCREEN_SCHEDULED,
            "first_round": CandidateStatus.INTERVIEW_SCHEDULED,
            "second_round": CandidateStatus.SECOND_ROUND_SCHEDULED,
            "final_round": CandidateStatus.FINAL_ROUND_SCHEDULED
        }
        
        new_status = status_map.get(round_type, CandidateStatus.INTERVIEW_SCHEDULED)
        self.update_status(candidate_id, new_status, 
                          f"{round_type.replace('_', ' ').title()} scheduled for {interview_date} at {interview_time}")
    
    def complete_interview_round(self, candidate_id: str, round_index: int, 
                                feedback: str, rating: int):
        """Mark interview round as completed with feedback."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        if round_index >= len(self.candidates[candidate_id]["interview_rounds"]):
            raise ValueError(f"Interview round {round_index} not found")
        
        self.candidates[candidate_id]["interview_rounds"][round_index]["completed"] = True
        self.candidates[candidate_id]["interview_rounds"][round_index]["feedback"] = feedback
        self.candidates[candidate_id]["interview_rounds"][round_index]["rating"] = rating
        self.candidates[candidate_id]["interview_rounds"][round_index]["completed_at"] = datetime.now().isoformat()
        
        round_type = self.candidates[candidate_id]["interview_rounds"][round_index]["round"]
        
        # Update status based on round type
        status_map = {
            "phone_screen": CandidateStatus.PHONE_SCREEN_COMPLETED,
            "first_round": CandidateStatus.FIRST_ROUND_COMPLETED,
            "second_round": CandidateStatus.SECOND_ROUND_COMPLETED,
            "final_round": CandidateStatus.FINAL_ROUND_COMPLETED
        }
        
        new_status = status_map.get(round_type, CandidateStatus.FIRST_ROUND_COMPLETED)
        self.update_status(candidate_id, new_status, 
                          f"{round_type.replace('_', ' ').title()} completed - Rating: {rating}/10")
        
        self._save_database()
    
    def add_phone_screen(self, candidate_id: str, date: str, time: str, 
                        screener: str, duration: str = "30 minutes"):
        """Schedule phone screening."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["phone_screen"] = {
            "date": date,
            "time": time,
            "screener": screener,
            "duration": duration,
            "scheduled_at": datetime.now().isoformat(),
            "completed": False,
            "notes": None,
            "outcome": None
        }
        
        self.update_status(candidate_id, CandidateStatus.PHONE_SCREEN_SCHEDULED,
                          f"Phone screen scheduled with {screener} on {date}")
        self._save_database()
    
    def complete_phone_screen(self, candidate_id: str, notes: str, outcome: str):
        """Complete phone screening with outcome."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["phone_screen"]["completed"] = True
        self.candidates[candidate_id]["phone_screen"]["notes"] = notes
        self.candidates[candidate_id]["phone_screen"]["outcome"] = outcome
        self.candidates[candidate_id]["phone_screen"]["completed_at"] = datetime.now().isoformat()
        
        self.update_status(candidate_id, CandidateStatus.PHONE_SCREEN_COMPLETED,
                          f"Phone screen completed - Outcome: {outcome}")
        self._save_database()
    
    def send_assessment(self, candidate_id: str, assessment_type: str, 
                       assessment_link: str, deadline: str):
        """Send technical/skill assessment to candidate."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["assessment_results"] = {
            "type": assessment_type,
            "link": assessment_link,
            "deadline": deadline,
            "sent_at": datetime.now().isoformat(),
            "completed": False,
            "score": None,
            "passed": None
        }
        
        self.update_status(candidate_id, CandidateStatus.ASSESSMENT_SENT,
                          f"{assessment_type} assessment sent - Deadline: {deadline}")
        self._save_database()
    
    def complete_assessment(self, candidate_id: str, score: int, passed: bool, notes: str = ""):
        """Record assessment completion and results."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["assessment_results"]["completed"] = True
        self.candidates[candidate_id]["assessment_results"]["score"] = score
        self.candidates[candidate_id]["assessment_results"]["passed"] = passed
        self.candidates[candidate_id]["assessment_results"]["notes"] = notes
        self.candidates[candidate_id]["assessment_results"]["completed_at"] = datetime.now().isoformat()
        
        new_status = CandidateStatus.ASSESSMENT_PASSED if passed else CandidateStatus.ASSESSMENT_FAILED
        self.update_status(candidate_id, new_status,
                          f"Assessment completed - Score: {score}% - {'Passed' if passed else 'Failed'}")
        self._save_database()
    
    def add_reference_check(self, candidate_id: str, reference_name: str, 
                           relationship: str, contact: str):
        """Add reference check information."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        reference = {
            "name": reference_name,
            "relationship": relationship,
            "contact": contact,
            "contacted_at": datetime.now().isoformat(),
            "completed": False,
            "feedback": None,
            "recommendation": None
        }
        
        self.candidates[candidate_id]["reference_checks"].append(reference)
        
        if len(self.candidates[candidate_id]["reference_checks"]) == 1:
            self.update_status(candidate_id, CandidateStatus.REFERENCE_CHECK,
                              "Reference check initiated")
        
        self._save_database()
    
    def complete_reference_check(self, candidate_id: str, reference_index: int, 
                                feedback: str, recommendation: str):
        """Complete a reference check."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        if reference_index >= len(self.candidates[candidate_id]["reference_checks"]):
            raise ValueError(f"Reference check {reference_index} not found")
        
        self.candidates[candidate_id]["reference_checks"][reference_index]["completed"] = True
        self.candidates[candidate_id]["reference_checks"][reference_index]["feedback"] = feedback
        self.candidates[candidate_id]["reference_checks"][reference_index]["recommendation"] = recommendation
        self.candidates[candidate_id]["reference_checks"][reference_index]["completed_at"] = datetime.now().isoformat()
        
        self._save_database()
    
    def set_offer_details(self, candidate_id: str, salary: str, start_date: str, 
                         benefits: str = "", equity: str = ""):
        """Set offer details for candidate."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["offer_details"] = {
            "salary": salary,
            "start_date": start_date,
            "benefits": benefits,
            "equity": equity,
            "created_at": datetime.now().isoformat(),
            "sent_at": None,
            "response": None,
            "response_date": None
        }
        
        self.update_status(candidate_id, CandidateStatus.OFFER_APPROVED,
                          f"Offer approved - {salary}, start {start_date}")
        self._save_database()
    
    def send_offer(self, candidate_id: str):
        """Mark offer as sent to candidate."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["offer_details"]["sent_at"] = datetime.now().isoformat()
        self.update_status(candidate_id, CandidateStatus.OFFER_SENT,
                          "Offer letter sent to candidate")
        self._save_database()
    
    def record_offer_response(self, candidate_id: str, response: str, notes: str = ""):
        """Record candidate's response to offer (accepted/declined/negotiating)."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["offer_details"]["response"] = response
        self.candidates[candidate_id]["offer_details"]["response_date"] = datetime.now().isoformat()
        self.candidates[candidate_id]["offer_details"]["response_notes"] = notes
        
        status_map = {
            "accepted": CandidateStatus.OFFER_ACCEPTED,
            "declined": CandidateStatus.OFFER_DECLINED,
            "negotiating": CandidateStatus.NEGOTIATING
        }
        
        new_status = status_map.get(response.lower(), CandidateStatus.OFFER_SENT)
        self.update_status(candidate_id, new_status, notes or f"Candidate {response} offer")
        self._save_database()
    
    def reject_candidate(self, candidate_id: str, reason: str, stage: str):
        """Reject candidate with reason and stage."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["rejection_reason"] = {
            "reason": reason,
            "stage": stage,
            "rejected_at": datetime.now().isoformat()
        }
        
        self.update_status(candidate_id, CandidateStatus.REJECTED,
                          f"Rejected at {stage}: {reason}")
        self._save_database()
    
    def auto_screen_candidate(self, candidate_id: str, min_score: int = 60):
        """Automatically screen candidate based on match score."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        candidate = self.candidates[candidate_id]
        match_score = candidate.get("match_score", 0)
        
        if match_score >= min_score:
            self.update_status(candidate_id, CandidateStatus.SCREENING_PASSED,
                              f"Auto-screened: Score {match_score} meets threshold {min_score}")
            return True
        else:
            self.reject_candidate(candidate_id, 
                                f"Resume score {match_score} below threshold {min_score}",
                                "Resume Screening")
            self.update_status(candidate_id, CandidateStatus.SCREENING_REJECTED,
                              f"Auto-rejected: Score {match_score} below threshold {min_score}")
            return False
    
    def add_note(self, candidate_id: str, note: str):
        """Add a note to candidate's profile."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["notes"].append({
            "note": note,
            "timestamp": datetime.now().isoformat()
        })
        
        self._save_database()
    
    def get_stage_info(self, candidate_id: str) -> Dict[str, Any]:
        """Get current stage information and available actions."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        candidate = self.candidates[candidate_id]
        current_status = candidate['status']
        
        # Define stage progression map
        stage_progression = {
            CandidateStatus.APPLIED.value: {
                'stage_name': 'Application Review',
                'next_stages': [CandidateStatus.SCREENING_PASSED.value, CandidateStatus.SCREENING_REJECTED.value],
                'response_fields': ['screening_notes', 'screening_decision'],
                'can_reject': True
            },
            CandidateStatus.SCREENING_PASSED.value: {
                'stage_name': 'Phone Screen',
                'next_stages': [CandidateStatus.PHONE_SCREEN_SCHEDULED.value],
                'response_fields': ['phone_screen_date', 'phone_screen_time', 'screener_name'],
                'can_reject': True
            },
            CandidateStatus.PHONE_SCREEN_SCHEDULED.value: {
                'stage_name': 'Phone Screen Completion',
                'next_stages': [CandidateStatus.PHONE_SCREEN_COMPLETED.value],
                'response_fields': ['phone_screen_notes', 'phone_screen_outcome'],
                'can_reject': True
            },
            CandidateStatus.PHONE_SCREEN_COMPLETED.value: {
                'stage_name': 'Assessment',
                'next_stages': [CandidateStatus.ASSESSMENT_SENT.value, CandidateStatus.INTERVIEW_SCHEDULED.value],
                'response_fields': ['next_step_decision'],
                'can_reject': True
            },
            CandidateStatus.ASSESSMENT_SENT.value: {
                'stage_name': 'Assessment Review',
                'next_stages': [CandidateStatus.ASSESSMENT_PASSED.value, CandidateStatus.ASSESSMENT_FAILED.value],
                'response_fields': ['assessment_score', 'assessment_notes'],
                'can_reject': True
            },
            CandidateStatus.ASSESSMENT_PASSED.value: {
                'stage_name': 'Interview Scheduling',
                'next_stages': [CandidateStatus.INTERVIEW_SCHEDULED.value],
                'response_fields': ['interview_date', 'interview_time', 'interview_link', 'interviewers'],
                'can_reject': True
            },
            CandidateStatus.INTERVIEW_SCHEDULED.value: {
                'stage_name': 'First Interview',
                'next_stages': [CandidateStatus.FIRST_ROUND_COMPLETED.value],
                'response_fields': ['interview_feedback', 'interview_rating'],
                'can_reject': True
            },
            CandidateStatus.FIRST_ROUND_COMPLETED.value: {
                'stage_name': 'Second Round Decision',
                'next_stages': [CandidateStatus.SECOND_ROUND_SCHEDULED.value, CandidateStatus.REFERENCE_CHECK.value, CandidateStatus.OFFER_APPROVED.value],
                'response_fields': ['next_step_decision'],
                'can_reject': True
            },
            CandidateStatus.SECOND_ROUND_SCHEDULED.value: {
                'stage_name': 'Second Interview',
                'next_stages': [CandidateStatus.SECOND_ROUND_COMPLETED.value],
                'response_fields': ['interview_feedback', 'interview_rating'],
                'can_reject': True
            },
            CandidateStatus.SECOND_ROUND_COMPLETED.value: {
                'stage_name': 'Final Round Decision',
                'next_stages': [CandidateStatus.FINAL_ROUND_SCHEDULED.value, CandidateStatus.REFERENCE_CHECK.value, CandidateStatus.OFFER_APPROVED.value],
                'response_fields': ['next_step_decision'],
                'can_reject': True
            },
            CandidateStatus.FINAL_ROUND_SCHEDULED.value: {
                'stage_name': 'Final Interview',
                'next_stages': [CandidateStatus.FINAL_ROUND_COMPLETED.value],
                'response_fields': ['interview_feedback', 'interview_rating'],
                'can_reject': True
            },
            CandidateStatus.FINAL_ROUND_COMPLETED.value: {
                'stage_name': 'Reference Check',
                'next_stages': [CandidateStatus.REFERENCE_CHECK.value, CandidateStatus.OFFER_APPROVED.value],
                'response_fields': ['next_step_decision'],
                'can_reject': True
            },
            CandidateStatus.REFERENCE_CHECK.value: {
                'stage_name': 'Reference Check Completion',
                'next_stages': [CandidateStatus.OFFER_APPROVED.value],
                'response_fields': ['reference_check_notes'],
                'can_reject': True
            },
            CandidateStatus.OFFER_APPROVED.value: {
                'stage_name': 'Offer Sending',
                'next_stages': [CandidateStatus.OFFER_SENT.value],
                'response_fields': ['salary', 'start_date', 'benefits'],
                'can_reject': True
            },
            CandidateStatus.OFFER_SENT.value: {
                'stage_name': 'Offer Response',
                'next_stages': [CandidateStatus.OFFER_ACCEPTED.value, CandidateStatus.OFFER_DECLINED.value, CandidateStatus.NEGOTIATING.value],
                'response_fields': ['offer_response', 'response_notes'],
                'can_reject': False
            },
            CandidateStatus.NEGOTIATING.value: {
                'stage_name': 'Negotiation',
                'next_stages': [CandidateStatus.OFFER_ACCEPTED.value, CandidateStatus.OFFER_DECLINED.value],
                'response_fields': ['negotiation_notes', 'final_decision'],
                'can_reject': False
            },
            CandidateStatus.OFFER_ACCEPTED.value: {
                'stage_name': 'Onboarding',
                'next_stages': [CandidateStatus.HIRED.value],
                'response_fields': ['onboarding_date'],
                'can_reject': False
            }
        }
        
        stage_info = stage_progression.get(current_status, {
            'stage_name': current_status,
            'next_stages': [],
            'response_fields': [],
            'can_reject': False
        })
        
        stage_info['current_status'] = current_status
        return stage_info
    
    def fill_stage_response(self, candidate_id: str, response_data: Dict[str, Any]):
        """Fill response data for current stage."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        # Store stage response
        if 'stage_responses' not in self.candidates[candidate_id]:
            self.candidates[candidate_id]['stage_responses'] = {}
        
        current_status = self.candidates[candidate_id]['status']
        self.candidates[candidate_id]['stage_responses'][current_status] = {
            'data': response_data,
            'timestamp': datetime.now().isoformat()
        }
        
        self._save_database()
    
    def move_to_next_stage(self, candidate_id: str, next_status: str, notes: str = ""):
        """Move candidate to next stage after filling response."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        # Validate next status is allowed
        stage_info = self.get_stage_info(candidate_id)
        if next_status not in stage_info['next_stages']:
            raise ValueError(f"Cannot move from {stage_info['current_status']} to {next_status}")
        
        # Convert string to enum if needed
        try:
            status_enum = CandidateStatus(next_status)
        except ValueError:
            raise ValueError(f"Invalid status: {next_status}")
        
        self.update_status(candidate_id, status_enum, notes)
        self._save_database()
    
    def update_candidate_screening(self, candidate_id: str, new_score: int, new_resume_data: Dict[str, Any]):
        """Update candidate's screening score and resume data after rescreening."""
        if candidate_id not in self.candidates:
            raise ValueError(f"Candidate {candidate_id} not found")
        
        self.candidates[candidate_id]["match_score"] = new_score
        self.candidates[candidate_id]["resume_data"] = new_resume_data
        self.candidates[candidate_id]["last_rescreened"] = datetime.now().isoformat()
        
        self._save_database()
    
    def get_candidate(self, candidate_id: str) -> Optional[Dict[str, Any]]:
        """Get candidate details by ID."""
        return self.candidates.get(candidate_id)
    
    def get_candidates_by_status(self, status: CandidateStatus) -> List[Dict[str, Any]]:
        """Get all candidates with a specific status."""
        return [
            candidate for candidate in self.candidates.values()
            if candidate["status"] == status.value
        ]
    
    def get_candidates_by_position(self, position: str) -> List[Dict[str, Any]]:
        """Get all candidates for a specific position."""
        return [
            candidate for candidate in self.candidates.values()
            if candidate["position"] == position
        ]
    
    def get_top_candidates(self, position: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top candidates by match score for a position."""
        candidates = self.get_candidates_by_position(position)
        candidates.sort(key=lambda x: x["match_score"], reverse=True)
        return candidates[:limit]
    
    def get_all_candidates(self) -> List[Dict[str, Any]]:
        """Get all candidates."""
        return list(self.candidates.values())
    
    def get_pipeline_summary(self) -> Dict[str, int]:
        """Get summary of candidates in each stage of pipeline."""
        summary = {status.value: 0 for status in CandidateStatus}
        
        for candidate in self.candidates.values():
            status = candidate["status"]
            if status in summary:
                summary[status] += 1
        
        return summary
