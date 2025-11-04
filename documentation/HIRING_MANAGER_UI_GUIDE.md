# Hiring Manager UI Guide

## Overview

The Hiring Manager UI provides a modern, intuitive web interface for managing the complete hiring process from resume screening to offer acceptance. It implements the improved real-world hiring flow with multiple stages and automation.

## Accessing the UI

1. **Start the Flask application:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   ```
   http://localhost:5003
   ```

3. **Navigate to Hiring Manager:**
   - Click the **"Hiring Manager"** button on the homepage
   - Or go directly to: `http://localhost:5003/hiring_manager`

---

## Dashboard Overview

### Main Dashboard Features

**Statistics Cards:**
- Total Candidates
- Screening Passed
- Interviews Scheduled
- Offers Sent

**Pipeline Summary:**
- Visual representation of candidates at each stage
- Percentage breakdown
- Real-time updates

**Quick Actions:**
- Auto-Screen Candidates (with configurable threshold)
- Upload New Resumes
- View Analytics

**Stage Tabs:**
- Screening Passed
- Phone Screens
- Interviews
- Offers

---

## Complete Workflow

### 1. Upload & Screen Resumes

**From Homepage:**
1. Upload PDF resumes
2. Enter job description
3. Set screening threshold (default: 60)
4. Click "Rank Resumes"

**Auto-Screening:**
- Candidates scoring >= threshold: **Screening Passed** ✅
- Candidates scoring < threshold: **Screening Rejected** ❌
- Automatic rejection emails (optional)

---

### 2. Phone Screening

**Schedule Phone Screen:**
1. Go to "Screening Passed" tab
2. Click "Schedule Phone Screen" for a candidate
3. Fill in:
   - Date (e.g., January 30, 2025)
   - Time (e.g., 2:00 PM EST)
   - Screener name
   - Duration (15-30 minutes)
4. Check "Send invitation email"
5. Click "Schedule Phone Screen"

**Complete Phone Screen:**
1. After the call, click "Complete Screen"
2. Enter screening notes
3. Select outcome:
   - **Proceed to Assessment** → Send technical test
   - **Proceed to Interview** → Skip assessment
   - **On Hold** → Pause process
   - **Reject** → End process
4. Click "Complete Phone Screen"

---

### 3. Technical Assessment (Optional)

**Send Assessment:**
1. Click "Manage Assessment" for candidate
2. Select assessment type:
   - Technical Coding Challenge
   - System Design
   - Take-Home Project
   - Skills Test
3. Enter assessment link (e.g., HackerRank, CodeSignal)
4. Set deadline (typically 3-7 days)
5. Check "Send assessment email"
6. Click "Send Assessment"

**Record Results:**
1. After candidate completes, go to "Record Results" tab
2. Enter score (0-100)
3. Set passing threshold (default: 70)
4. Add notes
5. Check "Auto-reject if failed" (optional)
6. Click "Record Results"

---

### 4. Interview Rounds

**Schedule Interview:**
1. Click "Manage Interviews" for candidate
2. Select round type:
   - **First Round** (Technical + Behavioral)
   - **Second Round** (Team + Manager)
   - **Final Round** (Leadership + Culture)
3. Enter date and time
4. Enter meeting link (Zoom, Google Meet, etc.)
5. Enter interviewers (comma-separated)
6. Check "Send invitation email"
7. Click "Schedule Interview"

**Complete Interview:**
1. After interview, click "Complete" button
2. Enter detailed feedback
3. Rate candidate (1-10)
4. Click "Save Feedback"

**Multiple Rounds:**
- Schedule additional rounds as needed
- Each round tracked separately
- All feedback and ratings saved

---

### 5. Reference Checks

**Add References:**
1. Click "Reference Check" for candidate
2. Add 2-3 references:
   - Reference name
   - Relationship (Former Manager, Colleague, etc.)
   - Contact (email or phone)
3. Click "Add Reference"

**Complete Reference Check:**
1. After contacting reference, click "Complete"
2. Enter feedback from reference
3. Select recommendation:
   - Highly Recommended
   - Recommended
   - Neutral
   - Not Recommended
4. Click "Save"

---

### 6. Offer Management

**Approve & Send Offer:**
1. Click "Manage Offer" for candidate
2. Enter offer details:
   - Salary (e.g., $120,000 per year)
   - Start date (e.g., March 1, 2025)
   - Benefits summary
   - Equity/stock options (optional)
3. Check "Generate and send immediately" (optional)
4. Click "Approve Offer"

**Record Candidate Response:**
1. Go to "Record Response" tab
2. Select response:
   - ✅ **Accepted** → Candidate hired!
   - ❌ **Declined** → Offer rejected
   - 💬 **Negotiating** → Discussing terms
3. Add notes
4. Click "Record Response"

---

### 7. Rejection (Any Stage)

**Reject Candidate:**
1. From candidate detail page, click "Reject"
2. Select rejection stage:
   - Resume Screening
   - Phone Screen
   - Technical Assessment
   - Interview
   - Reference Check
3. Enter rejection reason
4. Add personalized feedback (optional)
5. Check "Send rejection email"
6. Click "Reject Candidate"

---

## Quick Actions

### Auto-Screen Candidates

**Purpose:** Automatically screen all "Applied" candidates based on match score

**Steps:**
1. Click "Auto-Screen Candidates" button
2. Set minimum score threshold:
   - Entry level: 50-60
   - Mid level: 60-70
   - Senior level: 70-80
   - Leadership: 80+
3. Click "Start Auto-Screening"

**Result:**
- Candidates >= threshold: Screening Passed
- Candidates < threshold: Screening Rejected
- Summary shows pass/reject counts

---

## Navigation

### From Dashboard:
- **View Candidate Details:** Click "View" button
- **Quick Actions:** Use action buttons on candidate cards
- **Stage Tabs:** Switch between hiring stages
- **Home:** Click "Home" button
- **All Candidates:** Click "All Candidates" button

### From Candidate Detail:
- **Back to Dashboard:** Click "Back" button
- **Manage Stages:** Use stage-specific buttons

---

## Tips for Success

### Best Practices:

1. **Set Appropriate Thresholds:**
   - Adjust based on role seniority
   - Monitor pass rates (target: 20-40%)

2. **Phone Screen First:**
   - Quick 15-30 min calls
   - Filter before expensive interviews
   - Verify salary alignment

3. **Use Assessments:**
   - Validate technical skills objectively
   - Set realistic passing scores
   - Give adequate time (3-7 days)

4. **Multiple Interview Rounds:**
   - First: Technical evaluation
   - Second: Team fit
   - Final: Leadership alignment
   - Get diverse perspectives

5. **Check References:**
   - Contact 2-3 references minimum
   - Prioritize former managers
   - Document everything

6. **Timely Communication:**
   - Send emails at each stage
   - Respond within 24-48 hours
   - Keep candidates informed

7. **Professional Rejections:**
   - Be respectful and kind
   - Provide constructive feedback
   - Keep door open for future

---

## Keyboard Shortcuts

- **Tab Navigation:** Use Tab key to navigate forms
- **Enter:** Submit forms
- **Esc:** Close modals

---

## Mobile Responsive

The UI is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

---

## Troubleshooting

### Issue: Candidate not showing in stage

**Solution:** Check candidate status - they may have moved to another stage

### Issue: Email not sending

**Solution:** 
1. Verify email configuration in `.env`
2. Check SMTP settings
3. For Gmail, use App Password

### Issue: Auto-screening not working

**Solution:**
1. Ensure candidates have "Applied" status
2. Check threshold value
3. Verify match scores exist

---

## Features Summary

✅ **Dashboard Overview** - Real-time pipeline visualization
✅ **Auto-Screening** - Configurable threshold-based filtering
✅ **Phone Screening** - Quick initial contact management
✅ **Technical Assessment** - Track coding challenges and tests
✅ **Multiple Interview Rounds** - First, Second, Final rounds
✅ **Reference Checks** - Structured reference tracking
✅ **Offer Management** - Complete offer lifecycle
✅ **Stage-Specific Rejection** - Detailed rejection tracking
✅ **Email Automation** - Notifications at each stage
✅ **Mobile Responsive** - Works on all devices
✅ **Modern UI** - Beautiful, intuitive interface

---

## Comparison: CLI vs Web UI

| Feature | CLI (hiring_manager.py) | Web UI |
|---------|------------------------|--------|
| **Interface** | Text-based menu | Visual dashboard |
| **Navigation** | Number selection | Click buttons |
| **Candidate View** | Text list | Cards with actions |
| **Pipeline View** | Text summary | Visual charts |
| **Multi-tasking** | Sequential | Multiple tabs |
| **Mobile Access** | ❌ No | ✅ Yes |
| **Ease of Use** | Moderate | Easy |
| **Speed** | Fast for power users | Fast for everyone |

**Recommendation:** Use Web UI for most users, CLI for automation/scripting

---

## Next Steps

After mastering the Hiring Manager UI:

1. **Explore AI Features:** Use AI Assistant for advanced insights
2. **Customize Workflow:** Adjust thresholds and stages for your needs
3. **Integrate Email:** Set up SMTP for automated notifications
4. **Track Metrics:** Monitor conversion rates and time-to-hire
5. **Train Team:** Onboard hiring team members

---

## Support

For issues or questions:
1. Check documentation in `documentation/` folder
2. Review `HIRING_FLOW_COMPARISON.md` for process details
3. See `REAL_WORLD_HIRING_GUIDE.md` for workflow examples

---

**Happy Hiring! 🚀**

The Hiring Manager UI makes professional recruitment accessible to everyone, combining the power of AI with an intuitive interface for better hiring decisions.
