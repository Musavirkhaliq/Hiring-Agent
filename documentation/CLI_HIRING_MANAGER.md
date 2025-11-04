# CLI Hiring Manager - User Guide

## Overview

The CLI Hiring Manager is a command-line interface for managing the complete hiring process with AI-powered assistance. It provides all the features of the web interface in a terminal-based format.

## Getting Started

### Running the CLI

```bash
python hiring_manager.py
```

### Requirements

- Python 3.8+
- GEMINI_API_KEY configured in `.env` file
- All dependencies installed (`pip install -r requirements.txt`)

---

## Main Menu

The CLI is organized into 4 sections:

### 📋 CANDIDATE MANAGEMENT (Options 1-4)
- Screen new candidates
- View and filter candidates
- **NEW: Manage candidate stages with AI**

### 🤖 AI-POWERED FEATURES (Options 5-9)
- AI screening recommendations
- AI phone screen questions
- AI assessment design
- AI interview questions
- AI offer recommendations

### 📞 STAGE ACTIONS (Options 10-19)
- Traditional stage-by-stage actions
- Schedule and complete interviews
- Send assessments
- Manage offers

### 📊 REPORTING (Options 20-22)
- Pipeline summary
- Status updates
- Exit

---

## New Features

### 1. Manage Candidate Stage (Option 4) 🆕

The most powerful new feature - manage candidates through the entire pipeline with AI assistance.

**What it does:**
- Shows current stage and status
- Displays next possible stages
- Lists required response fields
- Provides AI recommendations
- Allows stage transitions
- Enables rejection at any stage

**How to use:**
1. Select option 4 from main menu
2. Enter candidate ID
3. View current stage information
4. Choose action:
   - Fill response & move to next stage
   - Get AI recommendation
   - Reject candidate
   - Return to menu

**Example workflow:**
```
Enter candidate ID: John_Doe_20250104120000

STAGE MANAGEMENT - John Doe
Current Stage: Phone Screen
Status: Screening Passed
Can Reject: Yes

Next Possible Stages:
  1. Phone Screen Scheduled

Required Response Fields:
  • Phone Screen Date
  • Phone Screen Time
  • Screener Name

ACTIONS:
1. Fill Stage Response & Move to Next Stage
2. Get AI Recommendation for Current Stage
3. Reject Candidate
4. Back to Main Menu

Enter choice: 2

🤖 Getting AI recommendation...

AI PHONE SCREEN QUESTIONS
1. Tell me about your experience with Python and Django
   Purpose: Verify technical skills

2. What interests you about this position?
   Purpose: Assess motivation

[... more questions ...]
```

---

### 2. AI Screening Recommendation (Option 5) 🆕

Get AI-powered screening recommendations for candidates.

**Provides:**
- Pass/Reject/Review decision
- Confidence score (0-100%)
- Detailed rationale
- Key strengths
- Key concerns
- Suggested next step
- Screening notes

**Example:**
```
Enter candidate ID: Jane_Smith_20250104120001

AI SCREENING RECOMMENDATION
Decision: Pass (85% confidence)
Suggested Next Step: Phone Screen

Rationale:
  Strong technical background with 5+ years Python experience...

Key Strengths:
  ✓ Python, Django, REST APIs
  ✓ Strong problem-solving skills
  ✓ Relevant industry experience

Key Concerns:
  ⚠ Limited leadership experience

Screening Notes:
  Excellent technical fit, proceed to phone screen
```

---

### 3. AI Phone Screen Questions (Option 6) 🆕

Generate customized phone screen questions based on candidate profile.

**Provides:**
- 5-7 targeted questions
- Purpose of each question
- Tailored to candidate's background

**Example:**
```
AI PHONE SCREEN QUESTIONS

1. Tell me about your experience building REST APIs with Python
   Purpose: Verify technical skills

2. Describe a challenging bug you debugged recently
   Purpose: Problem-solving approach

3. What interests you about this position?
   Purpose: Assess motivation

[... more questions ...]
```

---

### 4. AI Assessment Design (Option 7) 🆕

Design customized technical assessments.

**Provides:**
- Assessment type recommendation
- Difficulty level
- Estimated time
- Topics to cover
- Suggested problems
- Evaluation criteria
- Passing score
- Platform recommendation

**Example:**
```
AI ASSESSMENT DESIGN
Type: Coding Challenge
Difficulty Level: Mid-Level
Estimated Time: 2 hours
Passing Score: 70%
Platform: HackerRank

Topics to Cover:
  • Python
  • Data Structures
  • API Design
  • Testing

Suggested Problems:
  1. REST API Design - Build a simple CRUD API
     Skills: Python, Flask, REST, Testing
  
  2. Algorithm Challenge - Optimize search function
     Skills: Data Structures, Algorithms, Optimization

Evaluation Criteria:
  • Code quality and organization
  • Test coverage
  • Performance optimization
  • Documentation
```

---

### 5. AI Interview Questions (Option 8) 🆕

Generate customized interview questions for any round.

**Provides:**
- 8-10 questions per round
- Question type (Technical/Behavioral/Situational)
- Difficulty level
- Expected answer points
- Follow-up questions

**Example:**
```
AI INTERVIEW QUESTIONS - First Round

1. Describe your approach to designing a scalable microservices architecture
   Type: Technical | Difficulty: Hard
   Expected Points: Service boundaries, communication patterns, data consistency
   Follow-up: How would you handle service failures?

2. Tell me about a time you had to make a technical decision with incomplete information
   Type: Behavioral | Difficulty: Medium
   Expected Points: Decision-making process, risk assessment, outcome

[... more questions ...]
```

---

### 6. AI Offer Recommendation (Option 9) 🆕

Get AI-powered offer recommendations with market analysis.

**Provides:**
- Recommended salary
- Salary range
- Equity recommendation
- Sign-on bonus
- Benefits highlights
- Start date recommendation
- Rationale
- Competitive analysis
- Negotiation room
- Retention risk

**Example:**
```
AI OFFER RECOMMENDATION
Recommended Salary: $95,000
Salary Range: $85,000 - $105,000
Equity: 0.1% - 0.3%
Sign-on Bonus: $10,000
Start Date: 2-4 weeks

Rationale:
  Mid-senior level with 5 years experience, strong technical skills...

Benefits Highlights:
  • Health insurance
  • 401k match
  • Unlimited PTO
  • Remote flexibility

Competitive Analysis:
  At market rate for this level in the region

Negotiation Room: 10-15%
Retention Risk: Low

Use this recommendation to create offer? (y/n): y
✓ Offer details saved
```

---

## Traditional Features (Enhanced)

All existing features remain available with improved integration:

### Screen New Candidates (Option 1)
- Load resumes from folder
- AI-powered ranking
- Auto-screening with threshold
- Email notifications
- Export to Excel

### View All Candidates (Option 2)
- List all candidates
- Show ID, name, email, position, score, status

### View Candidates by Status (Option 3)
- Filter by any status
- Quick overview of candidates in each stage

### Schedule Phone Screen (Option 10)
- Enter date, time, screener
- Send email invitation
- Update status

### Complete Phone Screen (Option 11)
- Enter notes and outcome
- Choose next step
- Send rejection email if needed

### Send Technical Assessment (Option 12)
- Choose assessment type
- Enter link and deadline
- Send email notification

### Record Assessment Results (Option 13)
- Enter score
- Set passing threshold
- Auto-reject if failed

### Schedule Interview Round (Option 14)
- Choose round type
- Enter date, time, link
- Add interviewers
- Send invitation

### Complete Interview Round (Option 15)
- Enter feedback and rating
- Get next step suggestions

### Initiate Reference Check (Option 16)
- Add multiple references
- Record contact information

### Approve & Send Offer (Option 17)
- Enter salary and benefits
- Generate offer letter
- Send via email

### Record Offer Response (Option 18)
- Track accepted/declined/negotiating
- Update status accordingly

### Reject Candidate (Option 19)
- Choose rejection stage
- Enter reason and feedback
- Send rejection email

### View Pipeline Summary (Option 20)
- See candidates in each stage
- View percentages
- Identify bottlenecks

### Send Status Update (Option 21)
- Custom message to candidate
- Track communication

---

## Tips for Using the CLI

### 1. Use AI Features First
Before taking action, use AI features to get recommendations:
- Check AI screening before scheduling phone screen
- Generate AI questions before interviews
- Get AI offer recommendation before making offer

### 2. Use Stage Management (Option 4)
The new stage management feature is the most efficient way to move candidates through the pipeline:
- See all options in one place
- Get AI recommendations inline
- Fill responses and move stages together

### 3. Keep Candidate IDs Handy
Candidate IDs are shown in format: `Name_YYYYMMDDHHMMSS`
- Copy/paste from "View All Candidates"
- Or use "View Candidates by Status" to find specific candidates

### 4. Leverage AI for Consistency
Use AI features for all candidates to maintain consistency:
- Same quality questions
- Fair assessments
- Market-based offers

### 5. Combine with Web Interface
Use CLI for quick actions, web interface for detailed review:
- CLI: Fast screening, AI recommendations
- Web: Detailed candidate profiles, email previews

---

## Keyboard Shortcuts

- `Ctrl+C` - Exit at any time
- `Enter` - Skip optional fields
- `y/n` - Quick yes/no responses

---

## Error Handling

### Common Errors

**"Candidate not found"**
- Check candidate ID spelling
- Use "View All Candidates" to verify ID

**"GEMINI_API_KEY not found"**
- Add API key to `.env` file
- Restart the CLI

**"Email service not configured"**
- Email features are optional
- Configure SMTP settings in `.env` if needed

**"No resumes found"**
- Add PDF files to `resumes/` folder
- Check file permissions

---

## Workflow Examples

### Example 1: Complete Hiring Process with AI

```
1. Screen New Candidates (Option 1)
   → Load resumes, get AI rankings
   → Auto-screen with threshold

2. Manage Candidate Stage (Option 4)
   → Get AI phone screen questions
   → Fill response, move to "Phone Screen Scheduled"

3. Complete Phone Screen (Option 11)
   → Enter notes

4. Manage Candidate Stage (Option 4)
   → Get AI recommendation
   → Move to "Interview Scheduled"

5. AI Interview Questions (Option 8)
   → Generate questions for interview

6. Complete Interview Round (Option 15)
   → Enter feedback and rating

7. AI Offer Recommendation (Option 9)
   → Get salary recommendation
   → Auto-create offer

8. Approve & Send Offer (Option 17)
   → Send offer letter

9. Record Offer Response (Option 18)
   → Mark as accepted
   → Status: Hired!
```

### Example 2: Quick Screening with AI

```
1. Screen New Candidates (Option 1)
   → Get AI rankings

2. AI Screening Recommendation (Option 5)
   → For each top candidate
   → Get Pass/Reject recommendation

3. Manage Candidate Stage (Option 4)
   → Move passed candidates to next stage
   → Reject failed candidates
```

### Example 3: Interview Preparation

```
1. View Candidates by Status (Option 3)
   → Select "Interview Scheduled"

2. AI Interview Questions (Option 8)
   → Generate questions for each candidate

3. Complete Interview Round (Option 15)
   → After interview, enter feedback

4. Manage Candidate Stage (Option 4)
   → Get AI evaluation
   → Decide next step
```

---

## Best Practices

1. **Use AI at Every Stage** - Get recommendations before making decisions
2. **Document Everything** - Enter detailed notes for future reference
3. **Be Consistent** - Use same process for all candidates
4. **Act Quickly** - Don't leave candidates waiting
5. **Communicate** - Send status updates regularly
6. **Review AI Recommendations** - AI assists, you decide
7. **Track Metrics** - Use pipeline summary to identify bottlenecks

---

## Comparison: CLI vs Web Interface

| Feature | CLI | Web |
|---------|-----|-----|
| Speed | ⚡ Fast | 🐢 Slower |
| AI Features | ✅ All | ✅ All |
| Stage Management | ✅ Yes | ✅ Yes |
| Email Preview | ❌ No | ✅ Yes |
| Visual Timeline | ❌ No | ✅ Yes |
| Bulk Actions | ✅ Easy | ⚠️ Limited |
| Mobile Friendly | ❌ No | ✅ Yes |
| Keyboard Shortcuts | ✅ Yes | ⚠️ Limited |

**Recommendation:** Use CLI for power users and quick actions, Web for detailed review and email management.

---

## Troubleshooting

### CLI Won't Start
```bash
# Check Python version
python --version  # Should be 3.8+

# Install dependencies
pip install -r requirements.txt

# Check .env file
cat .env  # Should have GEMINI_API_KEY
```

### AI Features Not Working
```bash
# Verify API key
echo $GEMINI_API_KEY

# Test API connection
python -c "import google.generativeai as genai; genai.configure(api_key='YOUR_KEY'); print('OK')"
```

### Database Issues
```bash
# Check database file
ls -la candidates_db.json

# Backup database
cp candidates_db.json candidates_db.backup.json

# Reset database (WARNING: Deletes all data)
rm candidates_db.json
```

---

## Support

For issues or questions:
1. Check this documentation
2. Review error messages
3. Check logs
4. Contact support team

---

**Happy Hiring! 🎉**
