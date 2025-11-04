"""Gemini AI agent for resume analysis."""
import google.generativeai as genai
import os
import json
import re
from typing import Dict, List, Tuple, Any
from constants import DEFAULT_WEIGHTS


class ResumeRankingAgent:
    """Agent that ranks resumes using Gemini API."""
    
    def __init__(self, api_key: str | None = None):
        """Initialize the agent with Gemini API key."""
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found. Set it as environment variable.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')  
    
    def _clean_response_text(self, text: str) -> str:
        """Clean up Gemini response text to extract JSON content."""
        text = text.strip()
        # Remove common markdown wrappers
        if "```json" in text:
            text = re.split(r'```json\s*', text)[1]
            text = re.split(r'```\s*$', text)[0].strip()
        elif "```" in text:
            parts = re.split(r'```', text)
            if len(parts) > 1:
                text = parts[1].strip() if len(parts) % 2 == 0 else parts[-1].strip()
        # Remove any leading/trailing non-JSON text
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        if json_match:
            text = json_match.group()
        return text
    
    def _extract_job_requirements(self, job_description: str) -> Dict[str, Any]:
        """Extract key required skills and expected experience from job description using Gemini."""
        prompt = f"""Analyze the following job description and extract:

- A list of 6-12 key required skills (technical and soft). Prioritize explicit requirements like languages, tools, frameworks, certifications, and experiences. Avoid generics like 'team player'.
- Estimated expected years of relevant experience (integer, e.g., 3-5 years -> 4).

Focus only on must-haves, not nice-to-haves. Respond strictly with valid JSON:
{{
    "skills": ["Python", "Machine Learning", "SQL", "Leadership", "AWS"],
    "expected_experience_years": 4
}}

Job Description:
{job_description}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned_text = self._clean_response_text(response.text)
            requirements = json.loads(cleaned_text)
            return {
                "skills": requirements.get("skills", []),
                "expected_experience_years": max(0, int(requirements.get("expected_experience_years", 3)))  # Default to 3 if invalid
            }
        except (json.JSONDecodeError, ValueError, KeyError):
            return {"skills": [], "expected_experience_years": 3}
    
    def _extract_resume_info(self, resume_text: str) -> Dict[str, Any]:
        """Extract structured information from resume using Gemini with improved prompt for accuracy."""
        prompt = f"""Carefully extract the following from the resume text. Be precise and infer only from explicit content:

1. Candidate's full name (string, use the most prominent name at the top of resume).
2. Email address (exact email with @ symbol).
3. Phone number (exact phone/mobile number).
4. Location/Address (city, state, country if present).
5. LinkedIn URL (if present).
6. List of 6-12 key possessed skills (technical and soft). Infer from experience, projects, tools mentioned. Prioritize specifics like 'PyTorch' over 'ML'.
7. Education: List of up to 3 most recent/relevant dicts with 'college': str, 'degree': str, 'gpa_or_notes': str (GPA if available, else notes like 'Honors').
8. Total years of relevant professional experience (integer, sum years in related roles; estimate if partial years).
9. Key achievements/projects: List of 3-5 brief strings highlighting quantifiable impacts (e.g., 'Developed app increasing user engagement by 30%').

Respond in strict, valid JSON format only (no extra text):
{{
    "candidate_name": "John Doe",
    "email": "john.doe@email.com",
    "phone": "+1-555-123-4567",
    "location": "San Francisco, CA",
    "linkedin": "linkedin.com/in/johndoe",
    "skills": ["Python", "TensorFlow", "Data Analysis", "Communication"],
    "education": [
        {{"college": "MIT", "degree": "MS in AI", "gpa_or_notes": "3.9 GPA"}},
        {{"college": "Harvard", "degree": "BS Computer Science", "gpa_or_notes": "Dean's List"}}
    ],
    "experience_years": 7,
    "achievements": [
        "Led AI project reducing costs by 25%",
        "Published paper on NLP in NeurIPS",
        "Built scalable backend for 1M users"
    ]
}}

If contact fields are not found, use null (not empty string):
{{
    "candidate_name": "Jane Smith",
    "email": null,
    "phone": null,
    "location": "New York, NY",
    "linkedin": null,
    ...
}}

Resume Text:
{resume_text}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned_text = self._clean_response_text(response.text)
            info = json.loads(cleaned_text)
            
            # Validate and default structure
            return {
                "candidate_name": str(info.get("candidate_name", "Unknown")),
                "email": info.get("email"),
                "phone": info.get("phone"),
                "location": info.get("location"),
                "linkedin": info.get("linkedin"),
                "skills": [str(s).strip() for s in info.get("skills", [])],
                "education": [
                    {
                        "college": str(e.get("college", "")),
                        "degree": str(e.get("degree", "")),
                        "gpa_or_notes": str(e.get("gpa_or_notes", ""))
                    }
                    for e in info.get("education", [])
                ],
                "experience_years": max(0, int(info.get("experience_years", 0))),
                "achievements": [str(a).strip() for a in info.get("achievements", [])]
            }
        except (json.JSONDecodeError, ValueError, KeyError):
            return {
                "candidate_name": "Unknown",
                "email": None,
                "phone": None,
                "location": None,
                "linkedin": None,
                "skills": [],
                "education": [],
                "experience_years": 0,
                "achievements": []
            }
    
    def _compute_match_score(self, requirements: Dict[str, Any], resume_info: Dict[str, Any], job_description: str, weights: Dict[str, int] = None) -> Tuple[int, str]:
        """function to compute weighted match score (0-100) with customizable weights.
        
        Default Weights:
        - Skills: 30%
        - Education: 20%
        - Experience: 20%
        - Achievements: 15%
        - Certifications: 10%
        - Cultural Fit: 5%
        
        Args:
            requirements: Dict with job skills and expected exp
            resume_info: Extracted from resume
            job_description: For context
            weights: Custom weights dict (must sum to 100)
            
        Returns:
            Tuple of (score: int, rationale: str)
        """
        # Default weights
        if weights is None:
            weights = DEFAULT_WEIGHTS
        
        # Normalize weights to ensure they sum to 100
        total_weight = sum(weights.values())
        if total_weight != 100:
            weights = {k: int((v / total_weight) * 100) for k, v in weights.items()}
        
        required_skills = requirements.get("skills", [])
        expected_exp = requirements.get("expected_experience_years", 3)
        skills = resume_info.get("skills", [])
        education = resume_info.get("education", [])
        exp_years = resume_info.get("experience_years", 0)
        achievements = resume_info.get("achievements", [])
        
        scores = {}
        rationales = {}
        
        # 1. Skills match
        if weights.get("skills", 0) > 0:
            max_score = weights["skills"]
            if required_skills and skills:
                skills_prompt = f"""Score the semantic match between required skills: {json.dumps(required_skills)}
and candidate skills: {json.dumps(skills)} for the job: {job_description[:400]}...

Score 0-{max_score} based on overlap, synonyms, and relevance. Higher for exact/strong matches.
Respond strict JSON: {{"score": 25, "rationale": "Strong skill alignment"}}"""
                try:
                    response = self.model.generate_content(skills_prompt)
                    cleaned = self._clean_response_text(response.text)
                    result = json.loads(cleaned)
                    scores["skills"] = max(0, min(max_score, int(result.get("score", 0))))
                    rationales["skills"] = result.get("rationale", "Assessed")
                except Exception:
                    scores["skills"] = 0
                    rationales["skills"] = "Unable to assess"
            else:
                scores["skills"] = 0
                rationales["skills"] = "No skills data"
        
        # 2. Education quality
        if weights.get("education", 0) > 0:
            max_score = weights["education"]
            if education:
                edu_prompt = f"""For the job: {job_description[:400]}..., judge this education: {json.dumps(education)}

Assess prestige, relevance to job, and academic performance.
Score 0-{max_score}. Respond strict JSON: {{"score": 18, "rationale": "Highly relevant degree"}}"""
                try:
                    response = self.model.generate_content(edu_prompt)
                    cleaned = self._clean_response_text(response.text)
                    result = json.loads(cleaned)
                    scores["education"] = max(0, min(max_score, int(result.get("score", 0))))
                    rationales["education"] = result.get("rationale", "Assessed")
                except Exception:
                    scores["education"] = 0
                    rationales["education"] = "Unable to assess"
            else:
                scores["education"] = 0
                rationales["education"] = "No education data"
        
        # 3. Experience
        if weights.get("experience", 0) > 0:
            max_score = weights["experience"]
            exp_ratio = exp_years / expected_exp if expected_exp > 0 else 0
            scores["experience"] = min(int(exp_ratio * max_score), max_score)
            if exp_years > expected_exp * 1.5:
                scores["experience"] = min(scores["experience"] + 2, max_score)
            rationales["experience"] = f"{exp_years} years vs expected {expected_exp}"
        
        # 4. Achievements
        if weights.get("achievements", 0) > 0:
            max_score = weights["achievements"]
            if achievements:
                ach_prompt = f"""For the job: {job_description[:400]}..., score these achievements: {json.dumps(achievements)}

Score 0-{max_score} for relevance and impact. Respond strict JSON: {{"score": 12, "rationale": "Strong project alignment"}}"""
                try:
                    response = self.model.generate_content(ach_prompt)
                    cleaned = self._clean_response_text(response.text)
                    result = json.loads(cleaned)
                    scores["achievements"] = max(0, min(max_score, int(result.get("score", 0))))
                    rationales["achievements"] = result.get("rationale", "Assessed")
                except Exception:
                    scores["achievements"] = 0
                    rationales["achievements"] = "Unable to assess"
            else:
                scores["achievements"] = 0
                rationales["achievements"] = "No achievements data"
        
        # 5. Certifications
        if weights.get("certifications", 0) > 0:
            max_score = weights["certifications"]
            cert_prompt = f"""Based on the resume text and job: {job_description[:300]}..., assess if candidate has relevant certifications.

Score 0-{max_score} based on relevance and value. Respond strict JSON: {{"score": 8, "rationale": "AWS certified"}}"""
            try:
                response = self.model.generate_content(cert_prompt)
                cleaned = self._clean_response_text(response.text)
                result = json.loads(cleaned)
                scores["certifications"] = max(0, min(max_score, int(result.get("score", 0))))
                rationales["certifications"] = result.get("rationale", "Assessed")
            except Exception:
                scores["certifications"] = 0
                rationales["certifications"] = "Unable to assess"
        
        # 6. Cultural Fit
        if weights.get("cultural_fit", 0) > 0:
            max_score = weights["cultural_fit"]
            fit_prompt = f"""Based on candidate profile and job: {job_description[:300]}..., assess cultural fit.

Consider communication style, values alignment, team collaboration indicators.
Score 0-{max_score}. Respond strict JSON: {{"score": 4, "rationale": "Good team fit indicators"}}"""
            try:
                response = self.model.generate_content(fit_prompt)
                cleaned = self._clean_response_text(response.text)
                result = json.loads(cleaned)
                scores["cultural_fit"] = max(0, min(max_score, int(result.get("score", 0))))
                rationales["cultural_fit"] = result.get("rationale", "Assessed")
            except Exception:
                scores["cultural_fit"] = 0
                rationales["cultural_fit"] = "Unable to assess"
        
        total_score = sum(scores.values())
        total_score = min(total_score, 100)
        
        rationale_parts = [
            f"{k.replace('_', ' ').title()}: {scores.get(k, 0)}/{weights.get(k, 0)} ({rationales.get(k, 'N/A')})"
            for k in weights.keys() if weights.get(k, 0) > 0
        ]
        rationale = " | ".join(rationale_parts)
        
        return total_score, rationale
    
    def _get_top_matching_skills(self, required_skills: List[str], candidate_skills: List[str]) -> List[str]:
        """Identify top 5 matching skills."""
        if not required_skills or not candidate_skills:
            return []
        
        prompt = f"""From the required skills list: {json.dumps(required_skills)},
find the top 5 most relevant matching skills from the candidate's skills list: {json.dumps(candidate_skills)}.
Consider synonyms and related terms.

Respond in strict JSON format:
{{
    "matching_skills": ["Skill 1", "Skill 2", "Skill 3", "Skill 4", "Skill 5"]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned_text = self._clean_response_text(response.text)
            result = json.loads(cleaned_text)
            return result.get("matching_skills", [])[:5]
        except Exception:
            return []

    def _generate_interview_questions(self, job_description: str, resume_info: Dict[str, Any], requirements: Dict[str, Any], question_type: str = "mixed") -> List[str]:
        """Generate targeted interview questions based on job description and candidate's resume.
        
        Args:
            job_description: The job requirements
            resume_info: Extracted candidate information
            requirements: Extracted job requirements
            question_type: Type of questions - "technical", "behavioral", "coding", "situational", "mixed"
            
        Returns:
            List of 5-8 interview questions
        """
        # Define question type specific instructions
        type_instructions = {
            "technical": """Focus ONLY on technical questions that:
- Assess deep knowledge of specific technologies, tools, and frameworks from the job description
- Test understanding of technical concepts, architectures, and best practices
- Probe technical problem-solving abilities
- Verify hands-on experience with required technical skills""",
            
            "behavioral": """Focus ONLY on behavioral questions that:
- Assess soft skills like teamwork, leadership, communication, and adaptability
- Use STAR method (Situation, Task, Action, Result) format
- Explore past experiences and how they handled challenges
- Evaluate cultural fit and work style""",
            
            "coding": """Focus ONLY on coding/programming questions that:
- Ask them to explain algorithms or data structures
- Request them to walk through their approach to solving coding problems
- Assess code quality, optimization, and debugging skills
- Test knowledge of programming paradigms and design patterns""",
            
            "situational": """Focus ONLY on situational/scenario-based questions that:
- Present hypothetical work scenarios relevant to the job
- Assess decision-making and problem-solving approach
- Test how they would handle specific challenges in the role
- Evaluate judgment and critical thinking""",
            
            "mixed": """Create a balanced mix of questions that:
1. Primarily assess alignment with job requirements (technical skills, experience level, key responsibilities)
2. Probe specific claims or projects mentioned in their resume
3. Identify gaps between their background and job needs
4. Assess problem-solving and cultural fit for the role
Include both technical and behavioral questions."""
        }
        
        instruction = type_instructions.get(question_type.lower(), type_instructions["mixed"])
        
        prompt = f"""Generate 5-8 targeted interview questions for a candidate based on:

Job Description:
{job_description}

Candidate Profile:
- Name: {resume_info.get('candidate_name', 'Unknown')}
- Skills: {', '.join(resume_info.get('skills', []))}
- Experience: {resume_info.get('experience_years', 0)} years
- Education: {json.dumps(resume_info.get('education', []))}
- Achievements: {json.dumps(resume_info.get('achievements', []))}

Required Skills: {', '.join(requirements.get('skills', []))}

{instruction}

Be specific and relevant to both the job description and candidate's background.

Respond in strict JSON format:
{{
    "questions": [
        "Question 1 here",
        "Question 2 here",
        "Question 3 here"
    ]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned_text = self._clean_response_text(response.text)
            questions_json = json.loads(cleaned_text)
            questions = questions_json.get("questions", [])
            return [str(q).strip() for q in questions if q]
        except Exception:
            # Fallback generic questions based on type
            fallback_questions = {
                "technical": [
                    "Can you describe your experience with the key technologies mentioned in the job description?",
                    "Explain your understanding of the main technical concepts required for this role.",
                    "What technical challenges have you faced and how did you solve them?",
                    "How do you approach learning new technologies?",
                    "Describe your experience with the tools and frameworks listed in the job requirements."
                ],
                "behavioral": [
                    "Tell me about a time when you had to work in a team to achieve a goal.",
                    "Describe a situation where you faced a significant challenge and how you overcame it.",
                    "How do you handle conflicts with team members?",
                    "Give an example of when you showed leadership.",
                    "Tell me about a time you failed and what you learned from it."
                ],
                "coding": [
                    "Explain your approach to writing clean, maintainable code.",
                    "How do you approach debugging complex issues?",
                    "Describe your experience with algorithms and data structures.",
                    "Walk me through how you would optimize a slow-performing application.",
                    "What design patterns do you commonly use and why?"
                ],
                "situational": [
                    "How would you handle a situation where project requirements change mid-development?",
                    "What would you do if you disagreed with a technical decision made by your team lead?",
                    "How would you prioritize tasks when facing multiple urgent deadlines?",
                    "If you discovered a critical bug in production, what steps would you take?",
                    "How would you approach onboarding to a new codebase?"
                ],
                "mixed": [
                    "Can you describe your experience with the key technologies mentioned in the job description?",
                    "Tell me about a challenging project you've worked on and how you approached it.",
                    "How do you stay updated with industry trends and technologies?",
                    "Describe a situation where you had to work in a team to achieve a goal.",
                    "What interests you most about this role and our organization?"
                ]
            }
            return fallback_questions.get(question_type.lower(), fallback_questions["mixed"])
    
    def analyze_resume(self, resume_text: str, job_description: str, question_type: str = "mixed", weights: Dict[str, int] = None) -> Dict[str, Any]:
        """Analyze a single resume against job requirements using enhanced mechanism."""
        # Step 1: Extract job requirements
        requirements = self._extract_job_requirements(job_description)
        
        # Step 2: Extract resume info
        resume_info = self._extract_resume_info(resume_text)
        
        # Step 3: Compute enhanced score with custom weights
        match_score, rationale = self._compute_match_score(requirements, resume_info, job_description, weights)
        
        # Step 4: Generate interview questions
        interview_questions = self._generate_interview_questions(job_description, resume_info, requirements, question_type)
        
        # Step 5: Get top matching skills
        top_skills = self._get_top_matching_skills(requirements.get("skills", []), resume_info.get("skills", []))
        
        return {
            "candidate_name": resume_info.get("candidate_name", "Unknown"),
            "email": resume_info.get("email"),
            "phone": resume_info.get("phone"),
            "location": resume_info.get("location"),
            "linkedin": resume_info.get("linkedin"),
            "match_score": match_score,
            "rationale": rationale,
            "required_skills": requirements.get("skills", []),
            "candidate_skills": resume_info.get("skills", []),
            "top_matching_skills": top_skills,
            "interview_questions": interview_questions,
            "education": resume_info.get("education", []),
            "experience_years": resume_info.get("experience_years", 0),
            "achievements": resume_info.get("achievements", [])
        }
    
    def rank_resumes(self, resumes: List[Tuple[str, str]], job_description: str, question_type: str = "mixed", weights: Dict[str, int] = None) -> List[Dict[str, Any]]:
        """Rank all resumes against job requirements.
        
        Args:
            resumes: List of tuples (filename, resume_text)
            job_description: Job requirements/description
            question_type: Type of interview questions to generate
            weights: Custom weights for evaluation criteria
            
        Returns:
            List of dicts with ranking results, sorted by match_score descending
        """
        results = []
        
        print(f"\nAnalyzing {len(resumes)} resumes...")
        
        for idx, (filename, resume_text) in enumerate(resumes, 1):
            print(f"Analyzing {idx}/{len(resumes)}: {filename}")
            
            analysis = self.analyze_resume(resume_text, job_description, question_type, weights)
            analysis["filename"] = filename
            results.append(analysis)
        
        # Sort by match_score descending
        results.sort(key=lambda x: x.get("match_score", 0), reverse=True)
        
        # Add rank
        for rank, result in enumerate(results, 1):
            result["rank"] = rank
        
        return results