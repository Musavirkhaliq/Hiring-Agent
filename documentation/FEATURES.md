# Resume Ranking Agent - Feature Overview

## 🎯 Core Functionality

### Intelligent Resume Analysis
- Extracts and analyzes PDF resumes using Google's Gemini AI
- Ranks candidates with detailed scoring and rationale
- Exports results to Excel with comprehensive data

## 🎨 Customizable Evaluation Criteria

### Six Evaluation Dimensions

1. **Skills Match (Default: 30%)**
   - Semantic analysis of technical and soft skills
   - Matches synonyms and related technologies
   - Example: "PyTorch" matches "deep learning frameworks"

2. **Education Quality (Default: 20%)**
   - Institution prestige and relevance
   - Degree alignment with job requirements
   - Academic performance (GPA, honors)

3. **Experience (Default: 20%)**
   - Years of relevant professional experience
   - Bonus for overqualification
   - Scaled to job requirements

4. **Achievements (Default: 15%)**
   - Project impact and quantifiable results
   - Alignment with job responsibilities
   - Innovation and leadership indicators

5. **Certifications (Default: 10%)**
   - Professional certifications
   - Industry-recognized credentials
   - Relevance to role requirements

6. **Cultural Fit (Default: 5%)**
   - Team collaboration indicators
   - Communication style assessment
   - Values alignment

### Flexible Weightage System

**Web Interface Features:**
- Interactive sliders for each criterion
- Real-time total calculation
- Visual warning if total ≠ 100%
- Automatic normalization if needed

**Use Case Examples:**

```
Technical Role:
- Skills: 40%
- Certifications: 15%
- Experience: 20%
- Education: 15%
- Achievements: 10%
- Cultural Fit: 0%

Leadership Role:
- Experience: 30%
- Achievements: 25%
- Skills: 20%
- Cultural Fit: 15%
- Education: 10%
- Certifications: 0%

Entry-Level Role:
- Education: 35%
- Skills: 25%
- Cultural Fit: 15%
- Achievements: 15%
- Experience: 5%
- Certifications: 5%
```

## 💬 Interview Question Generation

### Question Types

1. **Mixed (Default)**
   - Balanced technical and behavioral questions
   - Covers all aspects of the role
   - 5-8 questions per candidate

2. **Technical**
   - Deep dive into technologies and tools
   - Architecture and design patterns
   - Problem-solving approaches

3. **Behavioral**
   - STAR method questions
   - Past experiences and challenges
   - Soft skills assessment

4. **Coding**
   - Algorithm and data structure knowledge
   - Code quality and optimization
   - Debugging approaches

5. **Situational**
   - Hypothetical scenarios
   - Decision-making process
   - Critical thinking evaluation

### Question Personalization

Each question set is tailored to:
- Specific job requirements
- Candidate's background and experience
- Skills gaps identified in analysis
- Projects and achievements mentioned in resume

## 🚀 Usage Modes

### Command Line Interface
```bash
python main.py
```
- Interactive prompts
- Question type selection menu
- Console output with full details

### Web Interface
```bash
python app.py
```
- Modern, responsive UI
- Drag-and-drop file upload
- Interactive weight customization
- Expandable results view
- One-click Excel download

## 📊 Output Format

### Excel Export Includes:
- Candidate ranking
- Match scores (0-100)
- Detailed rationale for each criterion
- Personalized interview questions
- Source file references

### Web Results Display:
- Sortable candidate table
- Expandable rationale sections
- Collapsible question lists
- Applied weights summary
- Question type indicator

## 🔧 Technical Implementation

### AI-Powered Scoring
- Gemini 2.5 Flash model
- Semantic similarity analysis
- Context-aware evaluation
- Fallback mechanisms for reliability

### Flexible Architecture
- Modular design
- Easy to extend with new criteria
- Customizable prompts
- Robust error handling

## 📈 Benefits

1. **Time Savings**: Automate initial resume screening
2. **Consistency**: Standardized evaluation across all candidates
3. **Flexibility**: Adapt to different role requirements
4. **Insights**: Detailed rationale for each score
5. **Preparation**: Ready-to-use interview questions
6. **Customization**: Tailor evaluation to your priorities

## 🎓 Best Practices

### For Technical Roles
- Increase Skills and Certifications weight
- Use "Technical" or "Coding" question types
- Focus on specific technologies in job description

### For Leadership Roles
- Increase Experience and Achievements weight
- Use "Behavioral" or "Situational" question types
- Emphasize team management in job description

### For Entry-Level Roles
- Increase Education and Cultural Fit weight
- Use "Mixed" question type
- Focus on learning potential and adaptability

### For Specialized Roles
- Increase Certifications weight
- Use "Technical" question type
- Be specific about required credentials

## 🔮 Future Enhancements

Potential additions:
- Video interview analysis
- LinkedIn profile integration
- Automated reference checking
- Diversity and inclusion metrics
- Salary recommendation engine
- ATS integration
