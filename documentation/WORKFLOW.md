# Complete Hiring Agent Workflow

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    COMPLETE HIRING AGENT                         │
│                  Powered by Google Gemini AI                     │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                        INPUT METHODS                             │
├─────────────────────────────────────────────────────────────────┤
│  Web Interface          CLI Manager         Simple CLI           │
│  (app.py)              (hiring_manager.py)  (main.py)           │
│  - Upload resumes      - Interactive menu   - Basic ranking     │
│  - Dashboard           - Full features      - No tracking        │
│  - Visual pipeline     - Email automation   - Quick results      │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      CORE SERVICES                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌───────────────┐ │
│  │  PDF Extractor   │  │  Gemini Agent    │  │ Excel Export  │ │
│  │  - Parse PDFs    │  │  - AI Analysis   │  │ - Generate    │ │
│  │  - Extract text  │  │  - Score calc    │  │   reports     │ │
│  └──────────────────┘  │  - Questions     │  └───────────────┘ │
│                        └──────────────────┘                      │
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌───────────────┐ │
│  │ Candidate Track  │  │  Email Service   │  │ Offer Letters │ │
│  │  - Pipeline mgmt │  │  - SMTP send     │  │ - Generate    │ │
│  │  - Status track  │  │  - Templates     │  │   documents   │ │
│  │  - Timeline      │  │  - Automation    │  │ - Customize   │ │
│  └──────────────────┘  └──────────────────┘  └───────────────┘ │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      DATA STORAGE                                │
├─────────────────────────────────────────────────────────────────┤
│  candidates_db.json  │  offer_letters/  │  ranked_candidates.xlsx│
│  - All candidates    │  - Offer docs    │  - Excel reports       │
│  - Full history      │  - Per candidate │  - Downloadable        │
└─────────────────────────────────────────────────────────────────┘
```

## Hiring Pipeline Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    CANDIDATE JOURNEY                             │
└─────────────────────────────────────────────────────────────────┘

1. APPLICATION
   ├─ Upload Resume (PDF)
   ├─ AI Analysis & Scoring
   ├─ Status: "Applied"
   └─ Email: Application Received ✉️

2. SCREENING
   ├─ AI Evaluation (6 criteria)
   ├─ Match Score (0-100)
   ├─ Interview Questions Generated
   ├─ Status: "Under Screening"
   └─ Added to Tracking System

3. INTERVIEW SCHEDULING
   ├─ Select Top Candidates
   ├─ Set Date, Time, Link
   ├─ Status: "Interview Scheduled"
   └─ Email: Interview Invitation ✉️

4. INTERVIEW
   ├─ Conduct Interview
   ├─ Use Generated Questions
   ├─ Add Notes & Feedback
   └─ Status: "Interviewed"

5. DECISION
   ├─ Review Performance
   ├─ Make Hire/Reject Decision
   └─ Update Status

6A. OFFER (Selected)
   ├─ Generate Offer Letter
   ├─ Set Salary & Start Date
   ├─ Status: "Offer Sent"
   ├─ Email: Offer Letter ✉️
   └─ Wait for Response
       ├─ Accepted → Status: "Hired" ✓
       └─ Declined → Status: "Withdrawn"

6B. REJECTION (Not Selected)
   ├─ Status: "Rejected"
   ├─ Email: Professional Rejection ✉️
   └─ Optional: Personalized Feedback
```

## Feature Matrix

| Feature | Web Interface | CLI Manager | Simple CLI |
|---------|--------------|-------------|------------|
| Resume Screening | ✓ | ✓ | ✓ |
| AI Scoring | ✓ | ✓ | ✓ |
| Interview Questions | ✓ | ✓ | ✓ |
| Excel Export | ✓ | ✓ | ✓ |
| Candidate Tracking | ✓ | ✓ | ✗ |
| Email Automation | ✓ | ✓ | ✗ |
| Interview Scheduling | ✓ | ✓ | ✗ |
| Offer Letters | ✓ | ✓ | ✗ |
| Pipeline Dashboard | ✓ | ✗ | ✗ |
| Visual Timeline | ✓ | ✗ | ✗ |
| Quick Actions | ✓ | ✗ | ✗ |

## Email Automation Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    EMAIL TEMPLATES                               │
└─────────────────────────────────────────────────────────────────┘

1. APPLICATION RECEIVED
   Subject: Application Received - [Company]
   Content: Thank you, we're reviewing your application
   Trigger: When candidate added to system

2. INTERVIEW INVITATION
   Subject: Interview Invitation - [Position] at [Company]
   Content: Date, Time, Link, Interviewer
   Trigger: When interview scheduled

3. OFFER LETTER
   Subject: Job Offer - [Position] at [Company]
   Content: Salary, Start Date, Benefits
   Attachment: Formal offer letter (PDF)
   Trigger: When offer sent

4. REJECTION
   Subject: Application Update - [Position] at [Company]
   Content: Professional rejection, optional feedback
   Trigger: When candidate rejected

5. STATUS UPDATE
   Subject: Application Status Update - [Company]
   Content: Custom message
   Trigger: Manual or automated
```

## Evaluation Criteria

```
┌─────────────────────────────────────────────────────────────────┐
│                  AI SCORING ALGORITHM                            │
└─────────────────────────────────────────────────────────────────┘

Total Score = Σ (Criterion Score × Weight)

Default Weights:
├─ Skills (30%)         → Semantic matching, technical fit
├─ Education (20%)      → Degree relevance, institution prestige
├─ Experience (20%)     → Years, relevance to role
├─ Achievements (15%)   → Impact, quantifiable results
├─ Certifications (10%) → Professional credentials
└─ Cultural Fit (5%)    → Team alignment, values

Customizable: Adjust weights to match hiring priorities
Total must equal 100%
```

## Data Flow

```
Resume PDF
    ↓
PDF Extractor → Text
    ↓
Gemini AI → Analysis
    ↓
    ├─ Candidate Info (name, skills, education, experience)
    ├─ Match Score (0-100)
    ├─ Rationale (detailed explanation)
    └─ Interview Questions (5-8 tailored questions)
    ↓
Candidate Tracker → Database
    ↓
    ├─ candidates_db.json (persistent storage)
    ├─ Timeline tracking
    └─ Status management
    ↓
Email Service → Notifications
    ↓
Offer Generator → Documents
    ↓
Excel Exporter → Reports
```

## Integration Points

```
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL INTEGRATIONS                         │
└─────────────────────────────────────────────────────────────────┘

Current:
├─ Google Gemini AI (Resume analysis)
├─ SMTP Email (Gmail, Outlook, etc.)
└─ Local File System (Storage)

Future Possibilities:
├─ Google Calendar (Interview scheduling)
├─ Slack/Teams (Notifications)
├─ ATS Systems (Greenhouse, Lever, etc.)
├─ Background Check APIs
├─ Video Interview Platforms (Zoom, Meet)
└─ HRIS Systems (BambooHR, Workday)
```

## Security & Privacy

```
┌─────────────────────────────────────────────────────────────────┐
│                    DATA PROTECTION                               │
└─────────────────────────────────────────────────────────────────┘

✓ Environment variables for sensitive data
✓ .env file excluded from version control
✓ Local data storage (no cloud by default)
✓ SMTP encryption (TLS/SSL)
✓ Candidate data in JSON (easy to backup/delete)

Best Practices:
├─ Regular backups of candidates_db.json
├─ Secure API keys
├─ GDPR/privacy compliance
├─ Data retention policies
└─ Access control for hiring team
```

## Performance

```
┌─────────────────────────────────────────────────────────────────┐
│                    PROCESSING METRICS                            │
└─────────────────────────────────────────────────────────────────┘

Resume Analysis:
├─ PDF Extraction: ~1-2 seconds per resume
├─ AI Analysis: ~3-5 seconds per resume
├─ Total per candidate: ~5-10 seconds
└─ Batch of 10 resumes: ~1-2 minutes

Email Sending:
├─ Single email: ~1-2 seconds
└─ Batch emails: Sequential processing

Database Operations:
├─ Read: Instant (JSON file)
├─ Write: Instant (JSON file)
└─ Scalability: Suitable for 100s of candidates
```

## Troubleshooting Flow

```
Issue → Check → Solution

API Errors
├─ Check GEMINI_API_KEY in .env
├─ Verify API quota/limits
└─ Test with test_setup.py

Email Failures
├─ Check SENDER_EMAIL/PASSWORD
├─ Verify SMTP settings
├─ Use App Password for Gmail
└─ Test with test_setup.py

Candidates Not Saving
├─ Check file permissions
├─ Verify write access
└─ Check candidates_db.json

Import Errors
├─ Run: pip install -r requirements.txt
└─ Check Python version (3.8+)
```
