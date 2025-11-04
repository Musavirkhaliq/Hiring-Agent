# Stage Management - Quick Guide

## 🎯 What is Stage Management?

Stage Management allows you to fill out responses for each hiring stage and move candidates forward or reject them systematically.

## 🚀 Quick Start

### 1. Access Stage Management

1. Go to **Candidates** dashboard
2. Click on any candidate
3. Navigate to the **Actions** tab
4. Find the **Stage Management** section (purple box at top)

### 2. View Current Stage

The purple box shows:

- **Current Stage**: e.g., "Phone Screen"
- **Status**: e.g., "Screening Passed"
- **Response Form**: Fields to fill for this stage
- **Next Actions**: Buttons to move forward

### 3. Fill Stage Response

Complete the form fields shown:

**Example for Phone Screen:**

- Phone Screen Date: `2025-01-15`
- Phone Screen Time: `14:00`
- Screener Name: `John Doe`

**Example for Interview:**

- Interview Feedback: `Strong technical skills, good communication`
- Interview Rating: `8/10`

### 4. Move to Next Stage

Click one of the green buttons:

- ✅ **Phone Screen Scheduled**
- ✅ **Interview Scheduled**
- ✅ **Offer Approved**

The system will:

- Save your response
- Update the status
- Add to timeline
- Send emails (if configured)

### 5. Reject Candidate (Optional)

Click the red **Reject Candidate** button:

1. Enter rejection reason
2. Add feedback (optional)
3. Choose to send email
4. Confirm rejection

## 📋 Common Workflows

### Workflow 1: Schedule Phone Screen

**Current Stage**: Screening Passed

1. Fill in:
   - Date: `January 15, 2025`
   - Time: `2:00 PM EST`
   - Screener: `Sarah Johnson`
2. Click **Phone Screen Scheduled**
3. ✅ Done! Candidate moved to next stage

### Workflow 2: Complete Interview

**Current Stage**: Interview Scheduled

1. Fill in:
   - Feedback: `Excellent problem-solving skills. Answered all technical questions correctly.`
   - Rating: `9/10`
2. Click **First Round Completed**
3. Choose next action:
   - **Second Round Scheduled** (more interviews)
   - **Reference Check** (skip to references)
   - **Offer Approved** (make offer immediately)

### Workflow 3: Record Assessment Results

**Current Stage**: Assessment Sent

1. Fill in:
   - Score: `85`
   - Notes: `Strong performance on coding challenges`
2. Click **Assessment Passed** (if score ≥ 70)
3. ✅ Candidate moves to interview stage

### Workflow 4: Reject After Phone Screen

**Current Stage**: Phone Screen Completed

1. Fill in:
   - Notes: `Candidate lacks required experience`
2. Click **Reject Candidate**
3. Enter:
   - Reason: `Insufficient experience with Python`
   - Feedback: `Thank you for your interest. We encourage you to apply again in the future.`
4. Choose: Send email? **Yes**
5. ✅ Candidate rejected and notified

## 🎨 Visual Indicators

### Button Colors

- 🟢 **Green**: Positive progression (Pass, Approve, Schedule)
- 🔴 **Red**: Negative outcomes (Reject, Fail, Decline)

### Status Colors

- 🔵 **Blue**: In progress
- 🟢 **Green**: Hired
- 🔴 **Red**: Rejected

## ⚡ Pro Tips

1. **Fill responses before moving**: Always complete the form fields before clicking next stage buttons
2. **Use detailed notes**: More context helps with future decisions
3. **Check timeline**: Review the Timeline tab to see all stage transitions
4. **Bulk actions**: Use the hiring manager dashboard for bulk operations
5. **Email preview**: Use the existing email preview features before sending

## 🔄 Stage Flow Reference

```
Applied
  ↓
Screening Passed ──→ Screening Rejected
  ↓
Phone Screen Scheduled
  ↓
Phone Screen Completed
  ↓
Assessment Sent ──→ Assessment Failed
  ↓
Assessment Passed
  ↓
Interview Scheduled
  ↓
First Round Completed
  ↓
Second Round Scheduled (optional)
  ↓
Second Round Completed
  ↓
Final Round Scheduled (optional)
  ↓
Final Round Completed
  ↓
Reference Check
  ↓
Offer Approved
  ↓
Offer Sent
  ↓
Offer Accepted ──→ Offer Declined
  ↓
Hired
```

## ❓ FAQ

**Q: Can I skip stages?**
A: Yes! Some stages offer multiple next steps. For example, after First Round Completed, you can go directly to Offer Approved.

**Q: What if I make a mistake?**
A: You can manually update the status using the "Update Status" form below the stage management section.

**Q: Are responses saved automatically?**
A: Responses are saved when you click a "Next Action" button. Fill the form first, then click the button.

**Q: Can I reject at any stage?**
A: Yes, most stages allow rejection. The "Reject Candidate" button appears when rejection is allowed.

**Q: What happens to rejected candidates?**
A: They move to "Rejected" status and can be filtered out. You can still rescreen them later if needed.

**Q: Do emails send automatically?**
A: Emails send based on your configuration. The system will prompt you when email sending is available.

## 🎓 Best Practices

1. **Be Consistent**: Use the same format for notes across all candidates
2. **Be Timely**: Update stages as soon as decisions are made
3. **Be Thorough**: Complete all form fields for better record-keeping
4. **Be Professional**: Remember feedback may be shared with candidates
5. **Be Organized**: Use the timeline to track progress

## 🆘 Need Help?

- Check the full documentation: `STAGE_MANAGEMENT.md`
- Review the hiring workflow: `IMPROVED_HIRING_FLOW.md`
- See all features: `FEATURES.md`
