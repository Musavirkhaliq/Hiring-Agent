# Email Preview Feature

## Overview
Added email preview functionality to the candidate detail page. Now users can preview emails before sending them, allowing for review and editing.

## Features

### 1. Interview Invitation Email Preview
**Location**: Candidate Detail → Actions Tab → Schedule Interview

**Flow**:
1. Fill in interview details (date, time, link, interviewer)
2. Click "Preview Email" button
3. See formatted email with:
   - Recipient email
   - Subject line
   - Full email body
4. Options:
   - **Edit**: Go back and modify details
   - **Send Email**: Confirm and send

**Email Template**:
```
To: candidate@example.com
Subject: Interview Invitation - Software Engineer Position

Dear John Doe,

We are pleased to invite you for an interview for the Software Engineer position.

Interview Details:
• Date: Monday, January 20, 2025
• Time: 02:00 PM
• Interviewer: Jane Smith
• Meeting Link: https://zoom.us/j/123456789

Please confirm your availability by replying to this email...
```

### 2. Offer Letter Email Preview
**Location**: Candidate Detail → Actions Tab → Send Offer

**Flow**:
1. Fill in offer details (salary, start date, benefits)
2. Click "Preview Email" button
3. See formatted email with offer details
4. Options:
   - **Edit**: Go back and modify details
   - **Send Email**: Generate offer letter and send

**Email Template**:
```
To: candidate@example.com
Subject: Job Offer - Software Engineer Position

Dear John Doe,

Congratulations! We are delighted to offer you the position of Software Engineer.

Offer Details:
• Position: Software Engineer
• Salary: $80,000 per year
• Start Date: February 1, 2025
• Benefits: Health insurance, 401k, PTO

Please find the detailed offer letter attached to this email...
```

### 3. Rejection Email Preview
**Location**: Candidate Detail → Actions Tab → Reject Candidate

**Flow**:
1. Optionally add personalized feedback
2. Click "Preview Email" button
3. See formatted rejection email
4. Options:
   - **Edit**: Go back and modify feedback
   - **Send Email**: Confirm rejection and send

**Email Template**:
```
To: candidate@example.com
Subject: Application Update - Software Engineer Position

Dear John Doe,

Thank you for your interest in the Software Engineer position and for taking the time to interview with us.

After careful consideration, we have decided to move forward with other candidates whose qualifications more closely match our current needs.

Feedback:
[Your personalized feedback here]

We appreciate your interest in our company and wish you the best in your job search...
```

## User Interface

### Before Preview
```
┌─────────────────────────────────────────────────────┐
│ 📅 Schedule Interview                               │
│                                                      │
│ Date:  [2025-01-20]                                 │
│ Time:  [14:00]                                      │
│ Link:  [https://zoom.us/...]                       │
│                                                      │
│ [👁️ Preview Email]                                  │
└─────────────────────────────────────────────────────┘
```

### After Preview
```
┌─────────────────────────────────────────────────────┐
│ 📧 Email Preview                                    │
│ ┌─────────────────────────────────────────────────┐ │
│ │ To: john@example.com                            │ │
│ │ Subject: Interview Invitation - Software Eng... │ │
│ │                                                 │ │
│ │ Dear John Doe,                                  │ │
│ │                                                 │ │
│ │ We are pleased to invite you for an interview  │ │
│ │ for the Software Engineer position.            │ │
│ │                                                 │ │
│ │ Interview Details:                              │ │
│ │ • Date: Monday, January 20, 2025               │ │
│ │ • Time: 02:00 PM                               │ │
│ │ • Meeting Link: https://zoom.us/...            │ │
│ │ ...                                             │ │
│ └─────────────────────────────────────────────────┘ │
│                                                      │
│ [✏️ Edit]  [📤 Send Email]                          │
└─────────────────────────────────────────────────────┘
```

## Technical Implementation

### Frontend (JavaScript)
```javascript
// Preview function
function previewInterviewEmail() {
    // Get form data
    const date = document.getElementById('interview_date').value;
    const time = document.getElementById('interview_time').value;
    
    // Format date/time
    const dateObj = new Date(date + 'T' + time);
    const formattedDate = dateObj.toLocaleDateString(...);
    
    // Generate email content
    const subject = `Interview Invitation - ${position}`;
    const body = `Dear ${name},...`;
    
    // Show preview
    document.getElementById('subject').textContent = subject;
    document.getElementById('body').textContent = body;
    showPreview();
}

// Send function
function sendInterviewEmail() {
    const formData = new FormData();
    formData.append('interview_date', ...);
    
    fetch(`/schedule_interview/${candidateId}`, {
        method: 'POST',
        body: formData
    }).then(response => {
        if (response.ok) window.location.reload();
    });
}
```

### Backend (No Changes Required)
The existing Flask routes work as-is:
- `/schedule_interview/<candidate_id>`
- `/send_offer/<candidate_id>`
- `/reject_candidate/<candidate_id>`

## Benefits

### 1. Error Prevention
- ✅ Catch typos before sending
- ✅ Verify dates and times are correct
- ✅ Ensure links are valid
- ✅ Review tone and content

### 2. Professional Communication
- ✅ Consistent email formatting
- ✅ Professional templates
- ✅ Proper date/time formatting
- ✅ Clear, concise messaging

### 3. User Confidence
- ✅ See exactly what candidate will receive
- ✅ Make changes before committing
- ✅ Reduce anxiety about sending
- ✅ Better control over communication

### 4. Compliance
- ✅ Review for legal compliance
- ✅ Ensure proper language
- ✅ Verify all required information
- ✅ Maintain professional standards

## Email Templates

### Interview Invitation
- **Subject**: Interview Invitation - [Position] Position
- **Tone**: Professional, welcoming
- **Includes**: Date, time, link, interviewer
- **Call to Action**: Confirm availability

### Offer Letter
- **Subject**: Job Offer - [Position] Position
- **Tone**: Congratulatory, professional
- **Includes**: Salary, start date, benefits
- **Call to Action**: Accept offer

### Rejection
- **Subject**: Application Update - [Position] Position
- **Tone**: Respectful, appreciative
- **Includes**: Thank you, optional feedback
- **Call to Action**: None (closing)

## Customization

### Modify Email Templates
Edit the JavaScript functions in `candidate_detail_improved.html`:

```javascript
function previewInterviewEmail() {
    // Customize subject
    const subject = `Your Custom Subject - ${candidatePosition}`;
    
    // Customize body
    const body = `Your custom email template here...`;
    
    // Rest of code...
}
```

### Add New Email Types
1. Add new form in Actions tab
2. Create preview function
3. Create send function
4. Add backend route if needed

### Change Formatting
Modify the date/time formatting:
```javascript
const formattedDate = dateObj.toLocaleDateString('en-US', {
    weekday: 'long',  // or 'short'
    year: 'numeric',
    month: 'long',    // or 'short' or 'numeric'
    day: 'numeric'
});
```

## Testing

### Test Interview Email
1. Go to candidate detail page
2. Click Actions tab
3. Fill in interview details
4. Click "Preview Email"
5. ✅ Verify email looks correct
6. Click "Edit" to modify
7. Click "Preview Email" again
8. Click "Send Email"
9. ✅ Verify email sent successfully

### Test Offer Email
1. Fill in offer details
2. Click "Preview Email"
3. ✅ Verify salary, date, benefits
4. Click "Send Email"
5. ✅ Verify offer letter generated

### Test Rejection Email
1. Add optional feedback
2. Click "Preview Email"
3. ✅ Verify tone is professional
4. Click "Send Email"
5. ✅ Verify rejection sent

## Browser Compatibility

### Tested Browsers
- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

### Required Features
- JavaScript enabled
- Fetch API support
- Date/Time formatting support
- FormData API

## Troubleshooting

### Preview Not Showing
- Check browser console for errors
- Verify all required fields are filled
- Ensure JavaScript is enabled

### Email Not Sending
- Check network tab for failed requests
- Verify backend route is working
- Check email service configuration

### Formatting Issues
- Check date/time input values
- Verify locale settings
- Test with different browsers

## Future Enhancements

### Planned Features
1. **Rich Text Editor**: Format emails with bold, italic, etc.
2. **Email Templates**: Save and reuse custom templates
3. **Attachments**: Preview and attach files
4. **CC/BCC**: Add additional recipients
5. **Scheduling**: Schedule emails for later
6. **Tracking**: Track email opens and clicks
7. **AI Generation**: Use AI to generate personalized content

### Possible Improvements
1. **Inline Editing**: Edit email directly in preview
2. **Spell Check**: Check spelling before sending
3. **Tone Analysis**: Analyze email tone
4. **Template Library**: Choose from multiple templates
5. **Merge Fields**: Dynamic content insertion

## Summary

The email preview feature provides:
- ✅ Visual confirmation before sending
- ✅ Error prevention
- ✅ Professional templates
- ✅ Easy editing
- ✅ Better user experience
- ✅ Increased confidence

Users can now review all emails before sending, ensuring professional and accurate communication with candidates!
