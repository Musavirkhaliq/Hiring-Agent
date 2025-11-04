# Stage Management Feature

## Overview

The Stage Management feature allows hiring managers to systematically move candidates through the hiring pipeline by filling out stage-specific responses and transitioning to the next appropriate stage or rejecting candidates at any point.

## Key Features

### 1. **Current Stage Display**
- Shows the candidate's current stage in the hiring process
- Displays the stage name and current status
- Provides context about where the candidate is in the pipeline

### 2. **Stage Response Forms**
- Dynamic forms that adapt to each stage
- Capture relevant information for each stage:
  - **Application Review**: Screening notes, decision
  - **Phone Screen**: Date, time, screener name, notes, outcome
  - **Assessment**: Score, notes, pass/fail decision
  - **Interview Rounds**: Feedback, rating, interviewers
  - **Reference Check**: Notes, recommendations
  - **Offer**: Salary, start date, benefits

### 3. **Next Stage Actions**
- Smart buttons that show only valid next stages
- Prevents invalid stage transitions
- Color-coded buttons:
  - **Green**: Positive progression (e.g., "Screening Passed")
  - **Red**: Negative outcomes (e.g., "Assessment Failed")

### 4. **Reject at Any Stage**
- Ability to reject candidates at most stages
- Capture rejection reason and feedback
- Optional email notification to candidate
- Automatically updates status to "Rejected"

## How It Works

### Stage Progression Map

The system follows a logical progression through these stages:

1. **Applied** → Screening Passed/Rejected
2. **Screening Passed** → Phone Screen Scheduled
3. **Phone Screen Scheduled** → Phone Screen Completed
4. **Phone Screen Completed** → Assessment Sent OR Interview Scheduled
5. **Assessment Sent** → Assessment Passed/Failed
6. **Assessment Passed** → Interview Scheduled
7. **Interview Scheduled** → First Round Completed
8. **First Round Completed** → Second Round OR Reference Check OR Offer
9. **Second Round Scheduled** → Second Round Completed
10. **Second Round Completed** → Final Round OR Reference Check OR Offer
11. **Final Round Scheduled** → Final Round Completed
12. **Final Round Completed** → Reference Check OR Offer
13. **Reference Check** → Offer Approved
14. **Offer Approved** → Offer Sent
15. **Offer Sent** → Accepted/Declined/Negotiating
16. **Offer Accepted** → Hired

### Using the Feature

#### Step 1: View Current Stage
Navigate to a candidate's detail page and click on the "Actions" tab. The Stage Management section appears at the top with a purple gradient background.

#### Step 2: Fill Stage Response
Complete the form fields relevant to the current stage. For example:
- For phone screens: Enter date, time, and screener name
- For interviews: Provide feedback and rating
- For assessments: Record score and notes

#### Step 3: Move to Next Stage
Click one of the "Next Actions" buttons to move the candidate forward:
- The system validates the transition is allowed
- Response data is automatically saved
- Status is updated with timestamp
- Timeline is updated with notes

#### Step 4: Reject (Optional)
If the candidate doesn't meet requirements:
1. Click "Reject Candidate" button
2. Enter rejection reason
3. Optionally provide feedback for the candidate
4. Choose whether to send rejection email
5. Candidate status updates to "Rejected"

## API Endpoints

### GET `/stage/info/<candidate_id>`
Returns current stage information and available actions.

**Response:**
```json
{
  "success": true,
  "stage_info": {
    "stage_name": "Phone Screen",
    "current_status": "Screening Passed",
    "next_stages": ["Phone Screen Scheduled"],
    "response_fields": ["phone_screen_date", "phone_screen_time", "screener_name"],
    "can_reject": true
  },
  "candidate": { ... }
}
```

### POST `/stage/fill_response/<candidate_id>`
Saves response data for the current stage.

**Request:**
```json
{
  "response_data": {
    "phone_screen_date": "2025-01-15",
    "phone_screen_time": "14:00",
    "screener_name": "John Doe"
  }
}
```

### POST `/stage/move_next/<candidate_id>`
Moves candidate to the next stage.

**Request:**
```json
{
  "next_status": "Phone Screen Scheduled",
  "notes": "Phone screen scheduled with John Doe",
  "response_data": { ... }
}
```

### POST `/stage/reject/<candidate_id>`
Rejects candidate at current stage.

**Request:**
```json
{
  "reason": "Did not meet technical requirements",
  "feedback": "Thank you for your interest...",
  "send_email": true
}
```

## Benefits

1. **Structured Process**: Ensures all candidates go through proper stages
2. **Data Capture**: Collects relevant information at each stage
3. **Audit Trail**: Maintains complete history of decisions and transitions
4. **Flexibility**: Allows multiple paths (e.g., skip assessment, go straight to interview)
5. **Validation**: Prevents invalid stage transitions
6. **Transparency**: Clear view of current stage and next actions

## Example Workflow

### Scenario: Moving a candidate from screening to interview

1. **Current Stage**: Screening Passed
2. **Fill Response**: 
   - Phone screen date: January 15, 2025
   - Phone screen time: 2:00 PM
   - Screener: Sarah Johnson
3. **Action**: Click "Phone Screen Scheduled"
4. **Result**: 
   - Status updates to "Phone Screen Scheduled"
   - Response data saved
   - Timeline updated
   - Email invitation sent (if configured)

### Scenario: Rejecting after phone screen

1. **Current Stage**: Phone Screen Completed
2. **Fill Response**:
   - Notes: "Candidate lacks required experience"
   - Outcome: Reject
3. **Action**: Click "Reject Candidate"
4. **Enter Details**:
   - Reason: "Insufficient experience with required technologies"
   - Feedback: "Thank you for your time. We encourage you to apply again in the future."
5. **Result**:
   - Status updates to "Rejected"
   - Rejection email sent
   - Candidate removed from active pipeline

## Integration with Existing Features

- **Email Service**: Automatically sends notifications when configured
- **Timeline**: All stage transitions appear in candidate timeline
- **Notes**: Stage responses are stored and can be reviewed
- **Rescreen**: Can rescreen rejected candidates with updated criteria
- **AI Assistant**: Can analyze stage responses for insights

## Future Enhancements

- Bulk stage transitions for multiple candidates
- Custom stage definitions per position
- Automated stage transitions based on rules
- Stage-specific templates and checklists
- Analytics on time spent in each stage
- Bottleneck identification
