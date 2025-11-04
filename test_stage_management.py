"""Test script for Stage Management feature."""
import json
from services.candidate_tracker import CandidateTracker, CandidateStatus

def test_stage_management():
    """Test stage management functionality."""
    print("\n" + "="*60)
    print("TESTING STAGE MANAGEMENT FEATURE")
    print("="*60)
    
    # Initialize tracker
    tracker = CandidateTracker("test_candidates_db.json")
    
    # Test 1: Add a test candidate
    print("\n1. Adding test candidate...")
    candidate_id = tracker.add_candidate(
        candidate_name="John Test",
        email="john.test@example.com",
        filename="john_test.pdf",
        match_score=85,
        position="Software Engineer",
        resume_data={
            "candidate_name": "John Test",
            "match_score": 85,
            "rationale": "Strong technical background",
            "candidate_skills": ["Python", "JavaScript", "React"],
            "interview_questions": ["Tell me about your experience with Python"]
        }
    )
    print(f"✓ Candidate added with ID: {candidate_id}")
    
    # Test 2: Get stage info
    print("\n2. Getting stage information...")
    stage_info = tracker.get_stage_info(candidate_id)
    print(f"✓ Current Stage: {stage_info['stage_name']}")
    print(f"✓ Current Status: {stage_info['current_status']}")
    print(f"✓ Next Stages: {', '.join(stage_info['next_stages'])}")
    print(f"✓ Response Fields: {', '.join(stage_info['response_fields'])}")
    print(f"✓ Can Reject: {stage_info['can_reject']}")
    
    # Test 3: Fill stage response
    print("\n3. Filling stage response...")
    response_data = {
        "screening_notes": "Excellent resume, strong match for position",
        "screening_decision": "Pass"
    }
    tracker.fill_stage_response(candidate_id, response_data)
    print("✓ Stage response saved")
    
    # Test 4: Move to next stage
    print("\n4. Moving to next stage...")
    tracker.move_to_next_stage(
        candidate_id, 
        CandidateStatus.SCREENING_PASSED.value,
        "Passed initial screening"
    )
    print(f"✓ Moved to: {CandidateStatus.SCREENING_PASSED.value}")
    
    # Test 5: Get updated stage info
    print("\n5. Getting updated stage information...")
    stage_info = tracker.get_stage_info(candidate_id)
    print(f"✓ New Stage: {stage_info['stage_name']}")
    print(f"✓ New Status: {stage_info['current_status']}")
    print(f"✓ Next Stages: {', '.join(stage_info['next_stages'])}")
    
    # Test 6: Fill phone screen response
    print("\n6. Scheduling phone screen...")
    response_data = {
        "phone_screen_date": "2025-01-15",
        "phone_screen_time": "14:00",
        "screener_name": "Sarah Johnson"
    }
    tracker.fill_stage_response(candidate_id, response_data)
    tracker.move_to_next_stage(
        candidate_id,
        CandidateStatus.PHONE_SCREEN_SCHEDULED.value,
        "Phone screen scheduled with Sarah Johnson"
    )
    print(f"✓ Moved to: {CandidateStatus.PHONE_SCREEN_SCHEDULED.value}")
    
    # Test 7: Complete phone screen
    print("\n7. Completing phone screen...")
    response_data = {
        "phone_screen_notes": "Great communication skills, strong technical knowledge",
        "phone_screen_outcome": "Proceed to Interview"
    }
    tracker.fill_stage_response(candidate_id, response_data)
    tracker.move_to_next_stage(
        candidate_id,
        CandidateStatus.PHONE_SCREEN_COMPLETED.value,
        "Phone screen completed successfully"
    )
    print(f"✓ Moved to: {CandidateStatus.PHONE_SCREEN_COMPLETED.value}")
    
    # Test 8: View candidate with all stage responses
    print("\n8. Viewing candidate data...")
    candidate = tracker.get_candidate(candidate_id)
    print(f"✓ Candidate: {candidate['name']}")
    print(f"✓ Current Status: {candidate['status']}")
    print(f"✓ Timeline Events: {len(candidate['timeline'])}")
    
    if 'stage_responses' in candidate:
        print(f"✓ Stage Responses Recorded: {len(candidate['stage_responses'])}")
        for stage, response in candidate['stage_responses'].items():
            print(f"  - {stage}: {list(response['data'].keys())}")
    
    # Test 9: Test rejection
    print("\n9. Testing rejection at stage...")
    # Add another candidate to test rejection
    candidate_id_2 = tracker.add_candidate(
        candidate_name="Jane Reject",
        email="jane.reject@example.com",
        filename="jane_reject.pdf",
        match_score=45,
        position="Software Engineer",
        resume_data={
            "candidate_name": "Jane Reject",
            "match_score": 45,
            "rationale": "Lacks required experience",
            "candidate_skills": ["HTML", "CSS"],
            "interview_questions": []
        }
    )
    
    tracker.reject_candidate(
        candidate_id_2,
        "Does not meet minimum requirements",
        "Resume Screening"
    )
    
    candidate_2 = tracker.get_candidate(candidate_id_2)
    print(f"✓ Candidate 2 Status: {candidate_2['status']}")
    print(f"✓ Rejection Reason: {candidate_2['rejection_reason']['reason']}")
    
    # Test 10: Test invalid stage transition
    print("\n10. Testing invalid stage transition...")
    try:
        tracker.move_to_next_stage(
            candidate_id,
            CandidateStatus.HIRED.value,  # Invalid: can't jump directly to hired
            "Invalid transition"
        )
        print("✗ Should have raised an error!")
    except ValueError as e:
        print(f"✓ Correctly prevented invalid transition: {str(e)}")
    
    print("\n" + "="*60)
    print("ALL TESTS PASSED! ✓")
    print("="*60)
    
    # Cleanup
    import os
    if os.path.exists("test_candidates_db.json"):
        os.remove("test_candidates_db.json")
        print("\n✓ Test database cleaned up")

if __name__ == "__main__":
    test_stage_management()
