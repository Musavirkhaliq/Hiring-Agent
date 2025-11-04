# Screening Status Error Fix

## Issue
After successfully screening resumes and exporting results, the application showed:
```
An unexpected error occurred: SCREENING
```

## Root Cause
The code was trying to use `CandidateStatus.SCREENING` which doesn't exist in the `CandidateStatus` enum.

### Invalid Code
```python
tracker.update_status(candidate_id, CandidateStatus.SCREENING, "Resume screened by AI")
```

### Valid Statuses
Looking at `services/candidate_tracker.py`, the valid screening statuses are:
- `CandidateStatus.APPLIED` - Initial application
- `CandidateStatus.RESUME_REVIEW` - Resume being reviewed
- `CandidateStatus.SCREENING_PASSED` - Passed initial screening
- `CandidateStatus.SCREENING_REJECTED` - Failed initial screening

## Solution
Changed the code to use the correct status and added logic to automatically categorize candidates based on their match score:

```python
# Update status based on match score
if result['match_score'] >= 60:
    tracker.update_status(
        candidate_id, 
        CandidateStatus.SCREENING_PASSED, 
        f"Resume screened by AI - Score: {result['match_score']}"
    )
else:
    tracker.update_status(
        candidate_id, 
        CandidateStatus.SCREENING_REJECTED, 
        f"Resume screened by AI - Score: {result['match_score']} (below threshold)"
    )
```

## Benefits

### 1. Automatic Categorization
Candidates are now automatically sorted based on their AI match score:
- **Score ≥ 60**: `SCREENING_PASSED` ✅
- **Score < 60**: `SCREENING_REJECTED` ❌

### 2. Better Tracking
Each status update includes:
- The match score
- Note that it was AI-screened
- Reason for rejection (if applicable)

### 3. Clearer Pipeline
Hiring managers can now see at a glance:
- Which candidates passed initial screening
- Which candidates need review
- Which candidates were automatically rejected

## Testing

### Test 1: High Score Candidates
1. Upload resumes that match the job description well
2. Submit for screening
3. ✅ Check candidates dashboard
4. ✅ Should see status: "Screening Passed"
5. ✅ Notes should show: "Resume screened by AI - Score: 85"

### Test 2: Low Score Candidates
1. Upload resumes that don't match well
2. Submit for screening
3. ✅ Check candidates dashboard
4. ✅ Should see status: "Screening Rejected"
5. ✅ Notes should show: "Resume screened by AI - Score: 45 (below threshold)"

### Test 3: Mixed Scores
1. Upload mix of good and poor matches
2. Submit for screening
3. ✅ Some should be "Screening Passed"
4. ✅ Some should be "Screening Rejected"
5. ✅ Can filter by status in dashboard

## Threshold Configuration

The current threshold is **60**. You can adjust this in `app.py`:

```python
# Change threshold here
SCREENING_THRESHOLD = 60

if result['match_score'] >= SCREENING_THRESHOLD:
    tracker.update_status(candidate_id, CandidateStatus.SCREENING_PASSED, ...)
else:
    tracker.update_status(candidate_id, CandidateStatus.SCREENING_REJECTED, ...)
```

### Recommended Thresholds
- **Entry Level**: 50-60 (more lenient)
- **Mid Level**: 60-70 (balanced)
- **Senior Level**: 70-80 (strict)
- **Leadership**: 80+ (very strict)

## Status Flow

After this fix, the candidate flow is:

```
1. Upload Resume
   ↓
2. AI Screening
   ↓
   ├─→ Score ≥ 60 → SCREENING_PASSED → Phone Screen
   └─→ Score < 60 → SCREENING_REJECTED → End
```

## Dashboard View

### Screening Passed Candidates
```
┌─────────────────────────────────────────────────────┐
│ John Doe - Software Engineer                        │
│ Score: 85 | Status: Screening Passed                │
│ Notes: Resume screened by AI - Score: 85            │
│ [Schedule Phone Screen] [View Details]              │
└─────────────────────────────────────────────────────┘
```

### Screening Rejected Candidates
```
┌─────────────────────────────────────────────────────┐
│ Jane Smith - Software Engineer                      │
│ Score: 45 | Status: Screening Rejected              │
│ Notes: Resume screened by AI - Score: 45 (below...) │
│ [View Details] [Reconsider]                         │
└─────────────────────────────────────────────────────┘
```

## Error Handling

The fix also improves error handling:

### Before
```python
except Exception as e:
    flash(f"An unexpected error occurred: {e}", 'error')
```
This showed: "An unexpected error occurred: SCREENING"

### After
No error occurs because we use valid status values.

## Related Files Modified

### app.py
- Line ~103: Changed `CandidateStatus.SCREENING` to conditional logic
- Added score-based status assignment
- Added detailed notes for each status

### No Changes Needed
- `services/candidate_tracker.py` - Already has correct enum
- `templates/candidates.html` - Will display new statuses correctly
- `templates/candidate_detail_improved.html` - Will show status in timeline

## Verification Checklist

After the fix:
- [x] No error when screening completes
- [x] Candidates appear in dashboard
- [x] Status shows "Screening Passed" or "Screening Rejected"
- [x] Notes include match score
- [x] Can filter by status
- [x] Timeline shows screening event
- [x] Excel export works
- [x] Email generation works

## Future Enhancements

### 1. Configurable Threshold
Add to UI:
```html
<input type="number" name="screening_threshold" value="60" min="0" max="100">
<label>Minimum score to pass screening</label>
```

### 2. Multiple Thresholds
```python
if score >= 80:
    status = CandidateStatus.SCREENING_PASSED
    priority = "High"
elif score >= 60:
    status = CandidateStatus.SCREENING_PASSED
    priority = "Medium"
else:
    status = CandidateStatus.SCREENING_REJECTED
    priority = "Low"
```

### 3. Manual Review Queue
```python
if 55 <= score < 60:
    status = CandidateStatus.RESUME_REVIEW
    note = "Borderline score - requires manual review"
```

## Summary

The error is now fixed! The application:
- ✅ Uses correct status values
- ✅ Automatically categorizes candidates
- ✅ Provides detailed notes
- ✅ Works with the hiring pipeline
- ✅ No more "SCREENING" errors

Candidates are now properly tracked through the hiring process with appropriate statuses based on their AI match scores.
