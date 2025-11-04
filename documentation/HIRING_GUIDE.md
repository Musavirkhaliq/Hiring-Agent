# Complete Hiring Agent - User Guide

## Overview

This is now a complete hiring agent that handles the entire recruitment lifecycle from resume screening to sending offer letters and managing candidate communications.

## Features

### 1. Resume Screening & Ranking
- AI-powered resume analysis using Google Gemini
- Customizable evaluation criteria with adjustable weights
- Automated interview question generation
- Excel export of ranked candidates

### 2. Candidate Tracking System
- Track candidates through the entire hiring pipeline
- Status management: Applied → Screening → Interview → Offer → Hired/Rejected
- Timeline tracking for each candidate
- Notes and feedback system

### 3. Email Automation
- Application received confirmations
- Interview invitations with scheduling details
- Offer letter delivery
- Rejection emails with optional feedback
- Custom status updates

### 4. Interview Management
- Schedule interviews with date, time, and link
- Automated email invitations
- Track interview status

### 5. Offer Letter Generation
- Professional offer letter templates
- Customizable salary, start date, and benefits
- Automatic PDF generation
- Email delivery with attachments

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

**Required:**
- `GEMINI_API_KEY`: Your Google Gemini API key

**Optional (for email features):**
- `SENDER_EMAIL`: Email address for sending notifications
- `SENDER_PASSWORD`: App password (for Gmail, generate from account settings)
- `SMTP_SERVER`: SMTP server (default: smtp.gmail.com)
- `SMTP_PORT`: SMTP port (default: 587)

**Optional (for offer letters):**
- `COMPANY_NAME`: Your company name
- `COMPANY_ADDRESS`: Company address
- `HR_NAME`: HR manager name
- `HR_TITLE`: HR manager title

### 3. Gmail App Password Setup (if using Gmail)

1. Go to Google Account settings
2. Enable 2-Factor Authentication
3. Go to Security → App Passwords
4. Generate a new app password for "Mail"
5. Use this password in `SENDER_PASSWORD`

## Usage

### Option 1: Web Interface (Recommended)

```bash
python app.py
```

Then open `http://localhost:5003` in your browser.

**Features:**
- Upload resumes and enter job description
- View ranked results
- Access Candidates Dashboard
- Manage candidates through the hiring pipeline
- Schedule interviews
- Send offers
- Reject candidates

### Option 2: Command Line Interface

```bash
python hiring_manager.py
```

**Menu Options:**
1. Screen New Candidates - Analyze resumes from the `resumes/` folder
2. View All Candidates - See all candidates in the system
3. View Candidates by Status - Filter by pipeline stage
4. Schedule Interview - Set up interviews and send invitations
5. Send Offer Letter - Generate and send job offers
6. Reject Candidate - Send rejection emails
7. View Pipeline Summary - See hiring funnel statistics
8. Send Status Update - Send custom updates to candidates
9. Exit

### Option 3: Original Simple CLI

```bash
python main.py
```

Basic resume ranking without candidate tracking.

## Workflow Example

### Complete Hiring Process:

1. **Screen Candidates**
   - Upload resumes via web interface or use CLI
   - Enter job description and requirements
   - Select interview question type
   - Adjust evaluation criteria weights
   - Get AI-powered rankings

2. **Review Results**
   - View match scores and rationale
   - Review generated interview questions
   - Add candidates to tracking system with emails

3. **Schedule Interviews**
   - Select top candidates
   - Set interview date, time, and link
   - System sends automated invitation emails

4. **Make Decisions**
   - After interviews, update candidate status
   - Add notes and feedback

5. **Send Offers**
   - For selected candidates, generate offer letters
   - Specify salary, start date, and benefits
   - System sends offer via email with attachment

6. **Handle Rejections**
   - Send professional rejection emails
   - Optionally include personalized feedback

## Candidate Pipeline Stages

1. **Applied** - Initial application received
2. **Under Screening** - Resume being reviewed
3. **Interview Scheduled** - Interview date set
4. **Interviewed** - Interview completed
5. **Offer Sent** - Job offer extended
6. **Hired** - Candidate accepted offer
7. **Rejected** - Application declined
8. **Withdrawn** - Candidate withdrew

## Database

Candidate data is stored in `candidates_db.json` in the project root. This file is automatically created and updated.

**Backup:** Regularly backup this file to prevent data loss.

## Email Templates

The system includes professional email templates for:
- Application confirmations
- Interview invitations
- Offer letters
- Rejection notifications
- Status updates

All emails are HTML-formatted and include company branding.

## Customization

### Evaluation Criteria Weights

Default weights:
- Skills: 30%
- Education: 20%
- Experience: 20%
- Achievements: 15%
- Certifications: 10%
- Cultural Fit: 5%

Adjust these in the web interface or when calling the API.

### Interview Question Types

- **Mixed**: Balanced technical and behavioral (default)
- **Technical**: Focus on technical skills and knowledge
- **Behavioral**: STAR method, soft skills
- **Coding**: Programming and algorithms
- **Situational**: Scenario-based problem solving

## Troubleshooting

### Email Not Sending

1. Check `SENDER_EMAIL` and `SENDER_PASSWORD` in `.env`
2. For Gmail, ensure you're using an App Password, not your regular password
3. Check if 2FA is enabled on your Google account
4. Verify SMTP settings are correct

### Gemini API Errors

1. Verify `GEMINI_API_KEY` is set correctly
2. Check API quota and limits
3. Ensure you have access to Gemini 2.5 Flash model

### Candidates Not Saving

1. Check file permissions for `candidates_db.json`
2. Ensure the application has write access to the directory

## Best Practices

1. **Regular Backups**: Backup `candidates_db.json` regularly
2. **Email Testing**: Test email configuration with a test candidate first
3. **Privacy**: Keep `.env` file secure and never commit it to version control
4. **Data Retention**: Regularly archive old candidate data
5. **Feedback**: Always provide constructive feedback in rejection emails

## Support

For issues or questions:
1. Check this guide
2. Review error messages in the console
3. Verify environment configuration
4. Check API quotas and limits

## Future Enhancements

Potential additions:
- Calendar integration for interview scheduling
- SMS notifications
- Advanced analytics and reporting
- Integration with ATS systems
- Video interview scheduling
- Background check integration
- Onboarding workflow automation
