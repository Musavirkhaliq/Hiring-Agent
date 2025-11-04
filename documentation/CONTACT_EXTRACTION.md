# Contact Information Extraction

## Overview

The system now automatically extracts **accurate contact information** directly from resumes using AI, including:
- ✅ Full Name
- ✅ Email Address
- ✅ Phone Number
- ✅ Location/Address
- ✅ LinkedIn Profile

## How It Works

### 1. AI-Powered Extraction

When you upload a resume, the system uses Google's Gemini AI to:
1. **Scan the resume text** for contact information
2. **Extract exact details** (not placeholders)
3. **Validate the data** (email format, phone format, etc.)
4. **Store in candidate profile** for easy access

### 2. Intelligent Fallbacks

If contact information is not found:
- **Name**: Uses filename as fallback (e.g., "John_Doe_Resume.pdf" → "John Doe")
- **Email**: Generates placeholder (e.g., "candidate_john_doe@example.com")
- **Phone**: Stored as null (not shown if missing)
- **Location**: Stored as null (not shown if missing)
- **LinkedIn**: Stored as null (not shown if missing)

### 3. Data Validation

The system validates extracted data:
- **Email**: Must match valid email format (contains @, domain, etc.)
- **Phone**: Must contain at least 10 digits
- **Name**: Cleaned of prefixes (Mr., Mrs., Dr., etc.)
- **LinkedIn**: Automatically adds https:// if missing

## What You'll See

### Candidate Profile Header
```
┌─────────────────────────────────────────────────────┐
│  JD   John Doe                                      │
│       Senior Python Developer                       │
│                                                      │
│  📧 john.doe@email.com                              │
│  📱 +1-555-123-4567                                 │
│  📍 San Francisco, CA                               │
│  💼 linkedin.com/in/johndoe                         │
│  📅 Applied: 2025-11-04                             │
└─────────────────────────────────────────────────────┘
```

### Contact Information Card
```
┌─────────────────────────────────────────────────────┐
│  📇 Contact Information                             │
├─────────────────────────────────────────────────────┤
│  📧 john.doe@email.com                              │
│  📱 +1-555-123-4567                                 │
│  📍 San Francisco, CA                               │
│  💼 LinkedIn Profile (clickable link)               │
│  Position: Senior Python Developer                  │
└─────────────────────────────────────────────────────┘
```

## Benefits

### ✅ Accurate Data
- No more placeholder emails like "candidate_name@example.com"
- Real contact information extracted from resumes
- Ready to use for communication

### ✅ Time Savings
- No manual data entry required
- Automatic extraction during screening
- Instant availability in candidate profile

### ✅ Better Communication
- Send emails to real addresses
- Call candidates directly
- Connect on LinkedIn
- Know their location for remote/onsite decisions

### ✅ Professional Presentation
- Clean, organized contact display
- Icons for easy identification
- Clickable LinkedIn links
- Hidden fields if not available (no "N/A" clutter)

## Technical Details

### Extraction Process

```python
# 1. Upload Resume
resume_text = extract_text_from_pdf(resume_file)

# 2. AI Extraction
resume_info = agent._extract_resume_info(resume_text)
# Returns:
{
    "candidate_name": "John Doe",
    "email": "john.doe@email.com",
    "phone": "+1-555-123-4567",
    "location": "San Francisco, CA",
    "linkedin": "linkedin.com/in/johndoe",
    "skills": [...],
    "education": [...],
    ...
}

# 3. Validation & Storage
candidate_id = tracker.add_candidate(
    candidate_name=resume_info['candidate_name'],
    email=resume_info['email'],
    phone=resume_info['phone'],
    ...
)
```

### Data Structure

```json
{
  "id": "John_Doe_20251104103000",
  "name": "John Doe",
  "email": "john.doe@email.com",
  "phone": "+1-555-123-4567",
  "location": "San Francisco, CA",
  "linkedin": "https://linkedin.com/in/johndoe",
  "position": "Senior Python Developer",
  "match_score": 85,
  "resume_data": {
    "candidate_name": "John Doe",
    "email": "john.doe@email.com",
    "phone": "+1-555-123-4567",
    "location": "San Francisco, CA",
    "linkedin": "https://linkedin.com/in/johndoe",
    "skills": ["Python", "Django", "AWS"],
    "education": [
      {
        "college": "Stanford University",
        "degree": "BS Computer Science",
        "gpa_or_notes": "3.8 GPA"
      }
    ],
    "experience_years": 5,
    "achievements": [
      "Built scalable API serving 1M requests/day",
      "Led team of 5 developers"
    ]
  }
}
```

## Examples

### Example 1: Complete Contact Info

**Resume Contains:**
```
John Michael Doe
john.doe@gmail.com | +1-555-123-4567
San Francisco, CA 94102
linkedin.com/in/johndoe
```

**Extracted:**
- Name: "John Michael Doe"
- Email: "john.doe@gmail.com"
- Phone: "+1-555-123-4567"
- Location: "San Francisco, CA 94102"
- LinkedIn: "https://linkedin.com/in/johndoe"

### Example 2: Partial Contact Info

**Resume Contains:**
```
Jane Smith
jane.smith@company.com
New York, NY
```

**Extracted:**
- Name: "Jane Smith"
- Email: "jane.smith@company.com"
- Phone: null (not shown)
- Location: "New York, NY"
- LinkedIn: null (not shown)

### Example 3: Minimal Contact Info

**Resume Contains:**
```
Robert Johnson
```

**Extracted:**
- Name: "Robert Johnson"
- Email: "candidate_robert_johnson@example.com" (fallback)
- Phone: null
- Location: null
- LinkedIn: null

## Troubleshooting

### Issue: Email Not Extracted

**Possible Causes:**
- Email not in standard format
- Email embedded in image/logo
- Unusual email format

**Solution:**
- System will use fallback placeholder
- You can manually update in candidate profile
- Contact candidate to verify email

### Issue: Phone Number Not Extracted

**Possible Causes:**
- Phone number in unusual format
- International format not recognized
- Phone embedded in image

**Solution:**
- Field will be hidden (not shown as "N/A")
- You can manually add phone number
- Use email for initial contact

### Issue: Name Incorrect

**Possible Causes:**
- Multiple names in resume (references, etc.)
- Name in unusual format
- Resume header complex

**Solution:**
- System uses filename as fallback
- AI picks most prominent name
- You can manually correct in database

## Best Practices

### For Candidates
✅ **DO:**
- Put contact info at top of resume
- Use standard email format
- Include phone with country code
- Add LinkedIn URL

❌ **DON'T:**
- Embed contact info in images
- Use unusual email formats
- Omit contact information
- Use multiple email addresses

### For Recruiters
✅ **DO:**
- Verify extracted information
- Update manually if incorrect
- Use real emails for communication
- Check LinkedIn profiles

❌ **DON'T:**
- Assume all data is 100% accurate
- Ignore validation warnings
- Use placeholder emails for real communication

## Privacy & Security

### Data Handling
- Contact information extracted only from uploaded resumes
- Data stored securely in local database
- No external sharing of contact details
- GDPR/privacy compliant

### Data Access
- Only authorized users can view contact info
- Email addresses used only for hiring communication
- Phone numbers not shared externally
- LinkedIn links respect platform privacy

## Future Enhancements

Potential improvements:
- [ ] Extract work history details
- [ ] Parse multiple email addresses
- [ ] Detect preferred contact method
- [ ] Extract social media profiles
- [ ] Validate email deliverability
- [ ] Phone number formatting standardization
- [ ] Duplicate detection by email/phone

## Summary

The contact extraction feature provides:
- ✅ **Accurate** contact information from resumes
- ✅ **Automatic** extraction during screening
- ✅ **Validated** data with fallbacks
- ✅ **Professional** display in candidate profiles
- ✅ **Time-saving** - no manual data entry

**Status: ✅ Production Ready**
