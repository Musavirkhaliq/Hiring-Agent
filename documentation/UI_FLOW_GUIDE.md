# UI Flow Guide - AI Hiring Platform

## Navigation Flow

```
┌─────────────────────────────────────────────────────────────┐
│  🧠 AI Hiring Platform                                      │
│  ┌──────┬──────────┬──────────┬──────────┬──────────────┐  │
│  │ Home │Candidates│ Pipeline │AI Assistant│              │  │
│  └──────┴──────────┴──────────┴──────────┴──────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Page Flows

### 1. Home Page (Resume Screening)

```
┌─────────────────────────────────────────────────────────────┐
│                    Screen Resumes with AI                    │
│         Upload resumes and let AI rank candidates            │
└─────────────────────────────────────────────────────────────┘

Step Indicator:
[1] Job Details → [2] Upload → [3] Configure → [4] Review
 ✓                                                        

┌─────────────────────────────────────────────────────────────┐
│ STEP 1: Job Details                                          │
│                                                               │
│ Position: [Software Engineer                            ]    │
│                                                               │
│ Job Description:                                              │
│ [                                                        ]    │
│ [                                                        ]    │
│                                                               │
│ Interview Type: [Mixed (Technical + Behavioral)    ▼]        │
│                                                               │
│                    [Next: Upload Resumes →]                  │
└─────────────────────────────────────────────────────────────┘

↓

┌─────────────────────────────────────────────────────────────┐
│ STEP 2: Upload Resumes                                       │
│                                                               │
│ ┌───────────────────────────────────────────────────────┐   │
│ │         📤                                             │   │
│ │   Drag & Drop PDF Resumes Here                        │   │
│ │   or click to browse files                            │   │
│ └───────────────────────────────────────────────────────┘   │
│                                                               │
│ Selected Files:                                               │
│ ┌─────────────────────────────────────────────────────┐     │
│ │ 📄 John_Doe_Resume.pdf                          ✕   │     │
│ │ 📄 Jane_Smith_Resume.pdf                        ✕   │     │
│ └─────────────────────────────────────────────────────┘     │
│                                                               │
│ [← Back]              [Next: Configure Weights →]            │
└─────────────────────────────────────────────────────────────┘

↓

┌─────────────────────────────────────────────────────────────┐
│ STEP 3: Configure Weights (Total: 100%)                     │
│                                                               │
│ Skills:          [━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━] 30%      │
│ Education:       [━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━] 20%      │
│ Experience:      [━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━] 20%      │
│ Achievements:    [━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━] 15%      │
│ Certifications:  [━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━] 10%      │
│ Cultural Fit:    [━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━] 5%       │
│                                                               │
│ [← Back]              [Next: Review & Submit →]              │
└─────────────────────────────────────────────────────────────┘

↓

┌─────────────────────────────────────────────────────────────┐
│ STEP 4: Review Your Submission                              │
│                                                               │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 💼 Position: Software Engineer                          │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                               │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 📄 Job Description: Looking for experienced...          │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                               │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 📎 Resumes: 2 resume(s) uploaded                        │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                               │
│ [← Back]              [✨ Rank Resumes with AI]              │
└─────────────────────────────────────────────────────────────┘
```

### 2. Candidates Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│ 👥 All Candidates              [+ Screen New Resumes]       │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│ ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│ │    12    │  │    8     │  │    3     │  │    2     │    │
│ │   New    │  │    In    │  │  Offers  │  │  Hired   │    │
│ │  Apps    │  │Interview │  │   Sent   │  │          │    │
│ └──────────┘  └──────────┘  └──────────┘  └──────────┘    │
│                                                               │
├─────────────────────────────────────────────────────────────┤
│ 🔍 [Search candidates...]  [All Statuses ▼]                 │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│ Candidate      Position        Score    Status    Actions    │
│ ─────────────────────────────────────────────────────────── │
│ 👤 John Doe    Software Eng.    85     🟢 Interview  [View] │
│ 👤 Jane Smith  Data Scientist    92     🟡 Screening  [View] │
│ 👤 Bob Wilson  Product Mgr.      78     🔵 Offer      [View] │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

### 3. Candidate Profile (Tabbed Interface)

```
┌─────────────────────────────────────────────────────────────┐
│ [← Back to Candidates]                                       │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌───┐                                                       │
│  │ J │  John Doe                                    ┌─────┐ │
│  └───┘  Software Engineer                           │  85 │ │
│         📧 john@example.com                         │Score│ │
│         📅 Applied: Jan 15, 2025                    └─────┘ │
│         🏷️  Interview Scheduled                             │
│                                                               │
├─────────────────────────────────────────────────────────────┤
│ [Overview] [Resume] [Timeline] [Actions] [Notes]            │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│ OVERVIEW TAB:                                                │
│                                                               │
│ ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│ │ ⭐ Match     │  │ 📊 Status    │  │ 📧 Contact   │       │
│ │ Score: 85/100│  │ Interview    │  │ john@ex.com  │       │
│ └──────────────┘  └──────────────┘  └──────────────┘       │
│                                                               │
│ 💡 Key Skills:                                               │
│ [Python] [React] [AWS] [Docker] [Kubernetes]                │
│                                                               │
│ ❓ Suggested Interview Questions:                            │
│ 1. Describe your experience with microservices...           │
│ 2. How do you handle system scalability...                  │
│                                                               │
└─────────────────────────────────────────────────────────────┘

ACTIONS TAB:
┌─────────────────────────────────────────────────────────────┐
│ 📅 Schedule Interview                                        │
│ Date:  [2025-01-20]                                          │
│ Time:  [14:00]                                               │
│ Link:  [https://zoom.us/...]                                │
│ [📤 Schedule & Send Invite]                                  │
├─────────────────────────────────────────────────────────────┤
│ 📄 Send Offer                                                │
│ Salary:     [$80,000 per year]                              │
│ Start Date: [2025-02-01]                                     │
│ Benefits:   [Health, 401k, etc.]                             │
│ [✅ Generate & Send Offer]                                   │
├─────────────────────────────────────────────────────────────┤
│ ❌ Reject Candidate                                          │
│ Feedback:   [Optional personalized feedback...]             │
│ [🚫 Send Rejection]                                          │
└─────────────────────────────────────────────────────────────┘
```

### 4. Pipeline Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│ 🎯 Hiring Manager Dashboard                                 │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│ ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│ │    25    │  │    12    │  │    8     │  │    3     │    │
│ │  Total   │  │Screening │  │Interview │  │  Offers  │    │
│ │Candidates│  │  Passed  │  │Scheduled │  │   Sent   │    │
│ └──────────┘  └──────────┘  └──────────┘  └──────────┘    │
│                                                               │
├─────────────────────────────────────────────────────────────┤
│ 📊 Hiring Pipeline                                           │
│ Applied ████████ 8                                           │
│ Screening ██████ 6                                           │
│ Interview ████ 4                                             │
│ Offer ██ 2                                                   │
├─────────────────────────────────────────────────────────────┤
│ ⚡ Quick Actions                                             │
│ [🤖 Auto-Screen] [📤 Upload New] [📊 Analytics]             │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│ [Screening Passed] [Phone Screens] [Interviews] [Offers]    │
│                                                               │
│ Screening Passed (12 candidates)                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ John Doe - Software Engineer (Score: 85)                │ │
│ │ [📞 Schedule Phone Screen] [👁️ View]                    │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

### 5. AI Assistant Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│ 🤖 AI Hiring Assistant                                       │
│ Autonomous AI-powered hiring decisions and insights          │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│ ┌──────────────────┐  ┌──────────────────┐                  │
│ │ 🧠 Interview     │  │ 💰 Salary        │                  │
│ │    Analysis      │  │    Recommendation│                  │
│ │                  │  │                  │                  │
│ │ [Select Cand. ▼]│  │ [Select Cand. ▼]│                  │
│ │ [Notes...]       │  │ [Location: US  ]│                  │
│ │ [Analyze]        │  │ [Get Range]     │                  │
│ └──────────────────┘  └──────────────────┘                  │
│                                                               │
│ ┌──────────────────┐  ┌──────────────────┐                  │
│ │ 📧 Email         │  │ ⚖️ Compare       │                  │
│ │    Generator     │  │    Candidates    │                  │
│ │                  │  │                  │                  │
│ │ [Select Cand. ▼]│  │ [Select 2+    ▼]│                  │
│ │ [Type: Offer  ▼]│  │ [Position...]   │                  │
│ │ [Generate]       │  │ [Compare]       │                  │
│ └──────────────────┘  └──────────────────┘                  │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## Key UX Patterns

### 1. Progressive Disclosure
- Multi-step forms break complex tasks into manageable chunks
- Tabs organize related information without overwhelming users
- Expandable sections reveal details on demand

### 2. Visual Hierarchy
- Large, bold headings for primary content
- Color-coded badges for quick status recognition
- Icons provide visual cues for actions and categories

### 3. Feedback & Confirmation
- Loading overlays during AI processing
- Success messages after actions
- Confirmation dialogs for destructive actions
- Real-time validation on forms

### 4. Consistency
- Same navigation on every page
- Consistent button styles and colors
- Uniform spacing and layout
- Predictable interaction patterns

### 5. Accessibility
- Keyboard navigation support
- Screen reader friendly
- High contrast colors
- Clear focus indicators

## Mobile Responsive Behavior

### Desktop (>768px)
- Full navigation bar
- Multi-column layouts
- Side-by-side forms
- Expanded tables

### Tablet (768px)
- Stacked navigation
- 2-column grids
- Compact forms
- Scrollable tables

### Mobile (<768px)
- Hamburger menu
- Single column
- Full-width forms
- Card-based lists

## Color Coding System

### Status Colors
- 🔵 Blue: Applied/New
- 🟡 Yellow: Screening
- 🟣 Purple: Interview
- 🟢 Green: Offer/Hired
- 🔴 Red: Rejected

### Score Colors
- 🟢 Green (80-100): Excellent
- 🔵 Blue (70-79): Good
- 🟡 Yellow (60-69): Average
- 🔴 Red (<60): Poor

### Action Colors
- Primary (Blue): Main actions
- Success (Green): Positive actions
- Warning (Yellow): Caution actions
- Danger (Red): Destructive actions
