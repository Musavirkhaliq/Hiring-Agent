# Candidate Rescreening Feature

## Overview
The rescreening feature allows you to re-evaluate candidates with updated job descriptions, different criteria, or new evaluation weights. This is useful when:

- Job requirements have changed
- You want to re-evaluate with different priorities
- You need a fresh AI analysis
- A candidate was initially rejected but you want to reconsider them

## How to Use

### From Candidate Detail Page
1. Navigate to any candidate's profile
2. Click on the **Actions** tab
3. Click the **"Rescreen Now"** button at the top
4. Fill in the rescreening form with updated criteria
5. Click **"Rescreen Candidate"**

### From Candidates Dashboard
1. Go to the Candidates Dashboard
2. Find the candidate you want to rescreen
3. Click the **refresh icon** (🔄) button next to the "View" button
4. Fill in the rescreening form
5. Submit to rescreen

## Rescreening Form

### Required Fields
- **Job Description**: The updated or current job description to evaluate against
- **Screening Threshold**: Minimum score required to pass (default: 60)

### Optional Fields
- **Question Type**: Choose between Mixed, Technical Only, or Behavioral Only
- **Evaluation Weights**: Customize how different factors are weighted (must sum to 100%)
  - Skills (default: 30%)
  - Education (default: 20%)
  - Experience (default: 20%)
  - Achievements (default: 15%)
  - Certifications (default: 10%)
  - Cultural Fit (default: 5%)

## What Happens During Rescreening

1. **AI Re-evaluation**: The system extracts the resume text and runs it through the AI ranking agent with your new criteria
2. **Score Update**: The candidate's match score is updated with the new result
3. **Status Update**: Based on the new score and threshold:
   - If score ≥ threshold: Status updated to "Screening Passed"
   - If score < threshold: Status updated to "Screening Rejected"
4. **History Tracking**: A note is automatically added showing:
   - Old score vs new score
   - Score change (+/- points)
   - Timestamp of rescreening
5. **Resume Data Update**: All AI-generated insights are refreshed:
   - New rationale
   - Updated skill identification
   - Fresh interview questions

## Benefits

### For Hiring Managers
- **Flexibility**: Adapt to changing requirements without losing candidate data
- **Second Chances**: Give rejected candidates another look with updated criteria
- **Consistency**: Ensure all candidates are evaluated against the same current standards
- **Transparency**: Full history of all screening attempts is maintained

### For Recruiters
- **Efficiency**: No need to manually re-upload resumes
- **Accuracy**: AI provides fresh analysis with updated context
- **Tracking**: All rescreening events are logged in the candidate timeline

## Technical Details

### Backend Implementation
- **Route**: `/rescreen_candidate/<candidate_id>`
- **Methods**: GET (show form), POST (process rescreening)
- **Service**: Uses `ResumeRankingAgent` for AI analysis
- **Storage**: Updates stored in `candidates_db.json`

### Data Updated
```python
{
    "match_score": 85,  # Updated score
    "resume_data": {...},  # Fresh AI analysis
    "last_rescreened": "2025-11-04T10:30:00",  # Timestamp
    "timeline": [...],  # New status event added
    "notes": [...]  # Rescreening note added
}
```

### API Endpoints Used
- `CandidateTracker.update_candidate_screening()` - Updates score and data
- `CandidateTracker.update_status()` - Updates candidate status
- `CandidateTracker.add_note()` - Logs rescreening event

## Example Use Cases

### Case 1: Job Requirements Changed
**Scenario**: The position now requires Python instead of Java
**Action**: Rescreen all candidates with updated job description emphasizing Python
**Result**: Candidates with Python skills get higher scores

### Case 2: Reconsider Rejected Candidate
**Scenario**: A candidate was rejected but you want to give them another chance
**Action**: Rescreen with adjusted weights (e.g., more weight on experience, less on education)
**Result**: Candidate may pass with new criteria

### Case 3: Standardize Evaluations
**Scenario**: Early candidates were screened with different criteria
**Action**: Rescreen all candidates with standardized weights and description
**Result**: Fair comparison across all candidates

## Best Practices

1. **Document Changes**: Add a note explaining why you're rescreening
2. **Consistent Criteria**: Use the same criteria when comparing multiple candidates
3. **Review History**: Check the timeline to see all screening attempts
4. **Threshold Alignment**: Keep threshold consistent with your hiring standards
5. **Weight Balance**: Ensure weights reflect your actual priorities

## Limitations

- Requires the original resume PDF to still be available in the system
- Cannot change the candidate's actual resume content
- Previous screening results are overwritten (but logged in timeline)
- AI analysis quality depends on the job description clarity

## Future Enhancements

Potential improvements for future versions:
- Compare multiple screening results side-by-side
- Bulk rescreen multiple candidates at once
- Save and reuse screening templates
- A/B test different evaluation criteria
- Export rescreening history reports
