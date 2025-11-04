"""Conversational AI assistant for hiring queries."""
import google.generativeai as genai
import os
import json
from typing import List, Dict, Any


class AIChatAssistant:
    """Conversational AI assistant for hiring-related queries."""
    
    def __init__(self, api_key: str | None = None):
        """Initialize chat assistant."""
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        self.chat_history = []
    
    def chat(self, user_message: str, context: Dict[str, Any] = None) -> str:
        """Have a conversation about hiring decisions.
        
        Args:
            user_message: User's question or request
            context: Optional context (candidates, pipeline data, etc.)
        
        Returns:
            AI assistant's response
        """
        context = context or {}
        
        system_prompt = f"""You are an expert AI hiring assistant. You help with:
- Evaluating candidates
- Making hiring decisions
- Providing recruitment advice
- Analyzing hiring pipelines
- Suggesting improvements to hiring process

Current Context:
{json.dumps(context, indent=2) if context else "No specific context"}

Provide helpful, actionable advice. Be concise but thorough.
If asked about specific candidates or data not in context, ask for clarification.

User: {user_message}"""
    
    
        try:
            response = self.model.generate_content(system_prompt)
            assistant_response = response.text.strip()
            
            # Store in history
            self.chat_history.append({
                "role": "user",
                "message": user_message,
                "timestamp": str(os.times())
            })
            self.chat_history.append({
                "role": "assistant",
                "message": assistant_response,
                "timestamp": str(os.times())
            })
            
            return assistant_response
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}. Please try rephrasing your question."
    
    def get_hiring_advice(self, situation: str) -> str:
        """Get specific hiring advice for a situation."""
        prompt = f"""As an expert hiring consultant, provide advice for this situation:

{situation}

Provide:
1. Analysis of the situation
2. Recommended actions (3-5 specific steps)
3. Potential risks to consider
4. Best practices to follow

Be practical and actionable."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"Error generating advice: {str(e)}"
    
    def suggest_interview_strategy(self, candidate_profile: Dict[str, Any], 
                                   position: str) -> Dict[str, Any]:
        """Suggest interview strategy for a specific candidate."""
        prompt = f"""Design an optimal interview strategy for this candidate:

Position: {position}
Candidate Profile:
- Experience: {candidate_profile.get('resume_data', {}).get('experience_years', 0)} years
- Skills: {', '.join(candidate_profile.get('resume_data', {}).get('candidate_skills', [])[:10])}
- Match Score: {candidate_profile.get('match_score', 0)}/100

Provide interview strategy in JSON:
{{
    "interview_format": "Technical/Behavioral/Mixed/Panel",
    "duration": "30-60 minutes",
    "focus_areas": ["area1", "area2", "area3"],
    "key_questions_to_ask": ["question1", "question2", "question3"],
    "red_flags_to_watch": ["flag1", "flag2"],
    "success_indicators": ["indicator1", "indicator2"],
    "recommended_interviewers": ["role1", "role2"],
    "preparation_tips": "Tips for interviewer"
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            # Try to extract JSON
            import re
            json_match = re.search(r'\{.*\}', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return {"error": "Could not parse response"}
        except Exception as e:
            return {"error": str(e)}
    
    def analyze_candidate_risk(self, candidate_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze potential risks in hiring a candidate."""
        prompt = f"""Analyze potential hiring risks for this candidate:

Candidate: {candidate_data.get('name', 'Unknown')}
Position: {candidate_data.get('position', 'Unknown')}
Match Score: {candidate_data.get('match_score', 0)}/100
Experience: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:8])}

Provide risk analysis in JSON:
{{
    "overall_risk_level": "Low/Medium/High",
    "identified_risks": [
        {{"risk": "Risk description", "severity": "Low/Medium/High", "mitigation": "How to address"}}
    ],
    "confidence_factors": ["What makes this a safe hire"],
    "recommendation": "Proceed/Proceed with caution/Do not proceed",
    "additional_verification_needed": ["What to verify before hiring"]
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            import re
            json_match = re.search(r'\{.*\}', text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return {"error": "Could not parse response"}
        except Exception as e:
            return {"error": str(e)}
    
    def generate_onboarding_plan(self, candidate_data: Dict[str, Any]) -> str:
        """Generate personalized onboarding plan for hired candidate."""
        prompt = f"""Create a 30-60-90 day onboarding plan for this new hire:

Name: {candidate_data.get('name', 'New Hire')}
Position: {candidate_data.get('position', 'Position')}
Background: {candidate_data.get('resume_data', {}).get('experience_years', 0)} years experience
Skills: {', '.join(candidate_data.get('resume_data', {}).get('candidate_skills', [])[:8])}

Create a detailed onboarding plan with:
- First 30 days: Orientation and foundation
- Days 31-60: Skill building and integration
- Days 61-90: Independence and contribution

Include specific goals, milestones, and success metrics."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"Error generating onboarding plan: {str(e)}"
    
    def clear_history(self):
        """Clear chat history."""
        self.chat_history = []
    
    def get_history(self) -> List[Dict[str, Any]]:
        """Get chat history."""
        return self.chat_history
