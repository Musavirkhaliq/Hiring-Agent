# Candidate Rescreening Workflow

## Visual Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                    CANDIDATE RESCREENING FLOW                    │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────┐
│  Hiring Manager  │
│  Needs to        │
│  Rescreen        │
└────────┬─────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      ACCESS RESCREEN                             │
├─────────────────────────────────────────────────────────────────┤
│  Option A: Candidate Profile → Actions Tab → "Rescreen Now"     │
│  Option B: Candidates Dashboard → Click 🔄 Icon                 │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    RESCREEN FORM PAGE                            │
├─────────────────────────────────────────────────────────────────┤
│  Current Score: [85]                                             │
│  Current Status: [Screening Passed]                              │
│                                                                   │
│  📋 Job Description: [Updated requirements...]                   │
│  🎯 Threshold: [60]                                              │
│  ❓ Question Type: [Mixed ▼]                                     │
│  ⚖️ Weights:                                                     │
│     Skills:         [30]%                                        │
│     Education:      [20]%                                        │
│     Experience:     [20]%                                        │
│     Achievements:   [15]%                                        │
│     Certifications: [10]%                                        │
│     Cultural Fit:   [5]%                                         │
│                                                                   │
│  [Rescreen Candidate] [Cancel]                                   │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND PROCESSING                            │
├─────────────────────────────────────────────────────────────────┤
│  1. Validate form inputs                                         │
│  2. Load resume PDF from storage                                 │
│  3. Extract text from PDF                                        │
│  4. Call AI Ranking Agent (Gemini)                              │
│  5. Get new match score & analysis                              │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    AI ANALYSIS (GEMINI)                          │
├─────────────────────────────────────────────────────────────────┤
│  Input:                                                          │
│    • Resume text                                                 │
│    • Job description                                             │
│    • Evaluation weights                                          │
│    • Question type                                               │
│                                                                   │
│  Output:                                                         │
│    • New match score (0-100)                                     │
│    • Updated rationale                                           │
│    • Refreshed skill list                                        │
│    • New interview questions                                     │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    UPDATE CANDIDATE DATA                         │
├─────────────────────────────────────────────────────────────────┤
│  Old Score: 85  →  New Score: 72                                │
│  Score Change: -13 points                                        │
│                                                                   │
│  Updates:                                                        │
│    ✓ match_score = 72                                           │
│    ✓ resume_data = {new AI analysis}                            │
│    ✓ last_rescreened = "2025-11-04T10:30:00"                   │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    UPDATE STATUS                                 │
├─────────────────────────────────────────────────────────────────┤
│  IF new_score >= threshold (60):                                │
│    → Status = "Screening Passed"                                │
│    → Add timeline: "Rescreened - Score: 72"                     │
│                                                                   │
│  ELSE:                                                           │
│    → Status = "Screening Rejected"                              │
│    → Add timeline: "Rescreened - Below threshold"               │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ADD AUDIT TRAIL                               │
├─────────────────────────────────────────────────────────────────┤
│  Timeline Entry:                                                 │
│    • Status: "Screening Passed"                                  │
│    • Timestamp: "2025-11-04T10:30:00"                           │
│    • Notes: "Rescreened - Score: 72"                            │
│                                                                   │
│  Auto Note:                                                      │
│    "Candidate rescreened. Score changed from 85 to 72 (-13)"    │
└────────┬────────────────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    SHOW RESULTS                                  │
├─────────────────────────────────────────────────────────────────┤
│  ✅ Success Message:                                             │
│     "Candidate rescreened successfully! New score: 72/100"       │
│                                                                   │
│  → Redirect to Candidate Detail Page                            │
│  → Updated score visible immediately                             │
│  → Timeline shows rescreening event                              │
│  → Notes show score change                                       │
└─────────────────────────────────────────────────────────────────┘
```

## State Transitions

### Scenario 1: Score Improves (Rejected → Passed)
```
Before Rescreen:
  Score: 55
  Status: Screening Rejected
  
After Rescreen (with adjusted weights):
  Score: 68
  Status: Screening Passed ✅
  
Result: Candidate gets second chance!
```

### Scenario 2: Score Decreases (Passed → Rejected)
```
Before Rescreen:
  Score: 75
  Status: Screening Passed
  
After Rescreen (with stricter criteria):
  Score: 58
  Status: Screening Rejected ⚠️
  
Result: Candidate no longer meets requirements
```

### Scenario 3: Score Changes but Status Same
```
Before Rescreen:
  Score: 85
  Status: Screening Passed
  
After Rescreen (different weights):
  Score: 72
  Status: Screening Passed ✅
  
Result: Still qualified, but with different score
```

## Data Flow Diagram

```
┌──────────────┐
│  User Input  │
│  (Form Data) │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Flask Route Handler                 │
│  /rescreen_candidate/<id>            │
│                                      │
│  • Validate inputs                   │
│  • Get candidate data                │
│  • Load resume file                  │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  PDF Extractor Service               │
│  extract_text_from_pdf()             │
│                                      │
│  • Read PDF file                     │
│  • Extract text content              │
│  • Return plain text                 │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Resume Ranking Agent                │
│  rank_resumes()                      │
│                                      │
│  • Send to Gemini AI                 │
│  • Apply weights                     │
│  • Generate questions                │
│  • Return analysis                   │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Candidate Tracker                   │
│  update_candidate_screening()        │
│                                      │
│  • Update match_score                │
│  • Update resume_data                │
│  • Set last_rescreened               │
│  • Save to database                  │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Status & Timeline Update            │
│  update_status() + add_note()        │
│                                      │
│  • Determine new status              │
│  • Add timeline entry                │
│  • Create audit note                 │
│  • Save changes                      │
└──────┬───────────────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│  Response to User                    │
│                                      │
│  • Flash success message             │
│  • Redirect to profile               │
│  • Show updated data                 │
└──────────────────────────────────────┘
```

## Error Handling Flow

```
┌─────────────────────┐
│  Rescreen Request   │
└──────┬──────────────┘
       │
       ▼
   ┌───────────────────┐
   │ Candidate exists? │
   └───┬───────────┬───┘
       │ No        │ Yes
       ▼           ▼
   ┌────────┐  ┌──────────────────┐
   │ Error  │  │ Resume file      │
   │ 404    │  │ exists?          │
   └────────┘  └───┬──────────┬───┘
                   │ No       │ Yes
                   ▼          ▼
               ┌────────┐  ┌──────────────┐
               │ Error  │  │ Extract text │
               │ Flash  │  │ from PDF     │
               └────────┘  └───┬──────────┘
                               │
                               ▼
                           ┌──────────────┐
                           │ Text valid?  │
                           └───┬──────┬───┘
                               │ No   │ Yes
                               ▼      ▼
                           ┌────────┐  ┌──────────┐
                           │ Error  │  │ Call AI  │
                           │ Flash  │  │ Agent    │
                           └────────┘  └───┬──────┘
                                           │
                                           ▼
                                       ┌──────────┐
                                       │ Success! │
                                       │ Update   │
                                       │ Data     │
                                       └──────────┘
```

## Timeline Example

```
Candidate: John Doe
Position: Senior Python Developer

Timeline:
┌─────────────────────────────────────────────────────────────┐
│ 2025-11-01 09:00 AM                                         │
│ ● Applied                                                    │
│   Application received                                       │
├─────────────────────────────────────────────────────────────┤
│ 2025-11-01 09:05 AM                                         │
│ ● Screening Passed                                          │
│   Resume screened by AI - Score: 85                         │
├─────────────────────────────────────────────────────────────┤
│ 2025-11-04 10:30 AM                                         │
│ ● Screening Passed                                          │
│   Rescreened - Score: 72                                    │
│   Note: "Candidate rescreened. Score changed from 85 to    │
│          72 (-13)"                                          │
└─────────────────────────────────────────────────────────────┘
```

## Integration Points

### Existing Features
- ✅ Works with current candidate tracking
- ✅ Uses existing AI agent
- ✅ Integrates with timeline system
- ✅ Compatible with notes feature
- ✅ Maintains email history

### New Capabilities
- ✅ Re-evaluation on demand
- ✅ Flexible criteria adjustment
- ✅ Complete audit trail
- ✅ Status recalculation
- ✅ Fresh AI insights

## Performance Considerations

### Processing Time
- PDF extraction: ~1-2 seconds
- AI analysis: ~3-5 seconds
- Database update: <1 second
- **Total: ~5-8 seconds per rescreen**

### Resource Usage
- API calls: 1 Gemini API call per rescreen
- Storage: Minimal (only metadata updated)
- Memory: Same as initial screening

### Scalability
- Can handle concurrent rescreens
- No database locking issues
- Efficient PDF caching possible
- API rate limits apply (Gemini)

---

**Note:** This workflow maintains complete data integrity while providing flexibility to adapt to changing hiring needs.
