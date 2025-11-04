# Changelog - Complete Hiring Agent

## Version 2.2.0 - November 4, 2025

### 📇 Automatic Contact Information Extraction

**NEW: Extract accurate contact details from resumes**

#### What's New
- **Automatic Extraction**: AI extracts name, email, phone, location, and LinkedIn from resumes
- **Data Validation**: Validates email format, phone numbers, and URLs
- **Smart Fallbacks**: Uses filename for name if not found, generates placeholder email if needed
- **Clean Display**: Professional contact information display in candidate profiles
- **Privacy Compliant**: Secure handling of personal information

#### Features Added
1. **Enhanced Resume Parsing** (`services/gemini_agent.py`)
   - Extracts contact information along with skills and experience
   - Validates and cleans extracted data
   - Returns structured contact details

2. **Contact Extractor Service** (`services/contact_extractor.py`)
   - Dedicated service for contact information extraction
   - Email validation (format checking)
   - Phone number validation (minimum 10 digits)
   - URL cleaning and validation
   - Intelligent fallbacks

3. **Candidate Tracker Updates** (`services/candidate_tracker.py`)
   - Stores phone number, location, and LinkedIn
   - Enhanced candidate profile structure
   - Contact information in database

4. **UI Enhancements** (`templates/candidate_detail_improved.html`)
   - Display phone number with icon
   - Show location with map marker
   - Clickable LinkedIn profile link
   - Enhanced contact information card
   - Education and experience display
   - Key achievements section

5. **App Integration** (`app.py`)
   - Uses extracted email instead of placeholder
   - Passes phone number to candidate tracker
   - Handles missing contact information gracefully

#### Benefits
- ✅ No more placeholder emails
- ✅ Real contact information ready to use
- ✅ Professional candidate profiles
- ✅ Time savings (no manual data entry)
- ✅ Better communication with candidates

#### Technical Details
- AI-powered extraction using Gemini
- Validation and cleaning of all fields
- Graceful handling of missing data
- No breaking changes to existing functionality

#### Files Modified
- `services/gemini_agent.py` - Enhanced extraction
- `services/candidate_tracker.py` - Added contact fields
- `app.py` - Uses extracted contact info
- `templates/candidate_detail_improved.html` - Enhanced display

#### Files Created
- `services/contact_extractor.py` - Contact extraction service
- `documentation/CONTACT_EXTRACTION.md` - Feature documentation

---

## Version 2.1.0 - November 4, 2025

### 🔄 Candidate Rescreening Feature

**NEW: Re-evaluate candidates with updated criteria**

#### What's New
- **Rescreen Candidates**: Re-run AI evaluation with updated job descriptions or different criteria
- **Flexible Criteria**: Adjust evaluation weights and thresholds on-the-fly
- **Complete History**: Full audit trail of all rescreening events
- **Smart Status Updates**: Automatic status changes based on new scores
- **Multiple Access Points**: Rescreen from candidate profile or dashboard

#### Features Added
1. **Rescreen Route** (`/rescreen_candidate/<candidate_id>`)
   - GET: Display rescreening form with current candidate data
   - POST: Process rescreening with AI and update candidate

2. **Rescreen Form** (`templates/rescreen_candidate.html`)
   - Job description input (required)
   - Customizable evaluation weights (Skills, Education, Experience, etc.)
   - Question type selection (Mixed, Technical, Behavioral)
   - Screening threshold configuration
   - Previous results display for reference

3. **Backend Updates** (`services/candidate_tracker.py`)
   - New `update_candidate_screening()` method
   - Updates match score, resume data, and timestamp
   - Maintains data integrity

4. **UI Enhancements**
   - Rescreen button in candidate detail page (Actions tab)
   - Quick rescreen icon (🔄) in candidates dashboard
   - Visual feedback with score changes
   - Timeline integration

5. **Documentation**
   - Complete feature guide (RESCREEN_FEATURE.md)
   - Quick start guide (RESCREEN_QUICK_GUIDE.md)
   - Workflow diagram (RESCREEN_WORKFLOW.md)
   - Implementation summary

#### Use Cases
- ✅ Job requirements changed (e.g., Java → Python)
- ✅ Reconsider rejected candidates with new criteria
- ✅ Standardize evaluations across all candidates
- ✅ Get fresh AI analysis with updated context

#### Technical Details
- No breaking changes to existing functionality
- Backward compatible with current data
- Uses existing AI agent and PDF extraction
- Automatic timeline and notes logging
- ~5-8 seconds processing time per rescreen

#### Files Modified
- `app.py` - Added rescreen route
- `services/candidate_tracker.py` - Added update method
- `templates/rescreen_candidate.html` - New template
- `templates/candidate_detail_improved.html` - Added rescreen button
- `templates/candidates.html` - Added rescreen icon
- `documentation/README.md` - Updated features list

---

## New Features Added

### 🎯 Core Hiring Management

#### 1. Candidate Tracking System (`services/candidate_tracker.py`)
- Full pipeline management from application to hire
- 8 status stages: Applied, Screening, Interview Scheduled, Interviewed, Offer Sent, Hired, Rejected, Withdrawn
- Timeline tracking for each candidate
- Notes and feedback system
- JSON-based database (`candidates_db.json`)
- Pipeline analytics and summaries

#### 2. Email Automation (`services/email_service.py`)
- SMTP email service with Gmail support
- Professional HTML email templates:
  - Application received confirmations
  - Interview invitations with scheduling details
  - Offer letters with attachments
  - Rejection emails with optional feedback
  - Custom status updates
- Configurable via environment variables

#### 3. Offer Letter Generation (`services/offer_generator.py`)
- Professional offer letter templates
- Customizable company information
- Automatic file generation
- Includes salary, start date, benefits
- Saved to `offer_letters/` directory

#### 4. Complete Hiring Manager CLI (`hiring_manager.py`)
- Interactive menu-driven interface
- 9 main functions:
  1. Screen new candidates
  2. View all candidates
  3. Filter by status
  4. Schedule interviews
  5. Send offers
  6. Reject candidates
  7. View pipeline summary
  8. Send status updates
  9. Exit
- Integrates all hiring features

### 🌐 Web Interface Enhancements

#### 5. Candidates Dashboard (`templates/candidates.html`)
- Visual pipeline summary cards
- Sortable candidates table
- Status badges with color coding
- Score visualization (high/medium/low)
- Quick access to candidate details

#### 6. Candidate Detail Page (`templates/candidate_detail.html`)
- Complete candidate profile
- Resume analysis and skills
- Interview questions
- Timeline visualization
- Quick action forms:
  - Schedule interview
  - Send offer
  - Reject candidate
  - Add notes
- Status management

#### 7. Enhanced Main Interface (`templates/index.html`)
- Link to candidates dashboard
- Improved navigation

#### 8. Extended Flask Routes (`app.py`)
- `/candidates` - Dashboard view
- `/candidate/<id>` - Detail view
- `/schedule_interview/<id>` - Schedule interviews
- `/send_offer/<id>` - Send offers
- `/reject_candidate/<id>` - Reject candidates
- `/update_status/<id>` - Update status
- `/add_note/<id>` - Add notes

### 📚 Documentation

#### 9. Comprehensive Guides
- `HIRING_GUIDE.md` - Complete user guide
- `QUICK_START.md` - 5-minute setup guide
- `CHANGELOG.md` - This file
- Updated `README.md` - Overview and features

#### 10. Configuration
- Enhanced `.env.example` with all options
- `constants.py` - Centralized configuration

## Environment Variables Added

```bash
# Email Configuration
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Company Information
COMPANY_NAME=Your Company Name
COMPANY_ADDRESS=123 Business St, City, State 12345
HR_NAME=HR Manager Name
HR_TITLE=Human Resources Manager
```

## File Structure

```
.
├── app.py                          # Enhanced Flask app with new routes
├── hiring_manager.py               # NEW: Complete CLI hiring manager
├── main.py                         # Original simple CLI (unchanged)
├── config.py                       # Configuration
├── constants.py                    # NEW: Constants and defaults
├── candidates_db.json              # NEW: Auto-generated candidate database
├── services/
│   ├── candidate_tracker.py       # NEW: Candidate tracking system
│   ├── email_service.py           # NEW: Email automation
│   ├── offer_generator.py         # NEW: Offer letter generation
│   ├── gemini_agent.py            # Existing (unchanged)
│   ├── pdf_extractor.py           # Existing (unchanged)
│   └── excel_exporter.py          # Existing (unchanged)
├── templates/
│   ├── candidates.html            # NEW: Candidates dashboard
│   ├── candidate_detail.html      # NEW: Candidate detail page
│   ├── index.html                 # Enhanced with dashboard link
│   └── results.html               # Existing (unchanged)
├── offer_letters/                  # NEW: Auto-generated directory
├── HIRING_GUIDE.md                # NEW: Complete documentation
├── QUICK_START.md                 # NEW: Quick setup guide
├── CHANGELOG.md                   # NEW: This file
└── README.md                      # Updated with new features
```

## Backward Compatibility

All existing functionality remains intact:
- Original `main.py` CLI still works
- Web interface resume ranking unchanged
- Excel export unchanged
- All existing features preserved

## Usage Examples

### Web Interface
```bash
python app.py
# Open http://localhost:5003
# Click "View Candidates Dashboard"
```

### Complete CLI
```bash
python hiring_manager.py
# Follow interactive menu
```

### Original CLI
```bash
python main.py
# Original simple ranking
```

## What's Different?

### Before
- Resume screening only
- No candidate tracking
- No email automation
- Manual follow-up required

### After
- Complete hiring pipeline
- Automated candidate tracking
- Email automation for all stages
- Interview scheduling
- Offer letter generation
- Rejection management
- Pipeline analytics
- Web dashboard

## Next Steps

1. Configure email settings in `.env`
2. Test with sample candidates
3. Customize email templates if needed
4. Set up company information
5. Start using the complete hiring workflow!

## Support

For questions or issues:
1. Check `QUICK_START.md` for setup
2. Review `HIRING_GUIDE.md` for detailed docs
3. Verify `.env` configuration
4. Check console for error messages
