"""Extract contact information from resume text using AI."""
import google.generativeai as genai
import os
import json
import re
from typing import Dict, Any


class ContactExtractor:
    """Extract accurate contact details from resume text."""
    
    def __init__(self, api_key: str | None = None):
        """Initialize the contact extractor with Gemini API key."""
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
    
    def _clean_json_response(self, text: str) -> str:
        """Clean JSON from response."""
        text = text.strip()
        if "```json" in text:
            text = re.split(r'```json\s*', text)[1]
            text = re.split(r'```', text)[0].strip()
        elif "```" in text:
            parts = re.split(r'```', text)
            if len(parts) > 1:
                text = parts[1].strip()
        json_match = re.search(r'\{.*\}', text, re.DOTALL)
        if json_match:
            text = json_match.group()
        return text
    
    def extract_contact_info(self, resume_text: str) -> Dict[str, Any]:
        """Extract contact information from resume text.
        
        Args:
            resume_text: Full text extracted from resume PDF
            
        Returns:
            Dict with name, email, phone, location, linkedin
        """
        prompt = f"""Extract the candidate's contact information from this resume text. Be VERY precise and only extract information that is explicitly present.

IMPORTANT RULES:
1. Extract the EXACT name as written in the resume (usually at the top)
2. Extract the EXACT email address (look for @ symbol)
3. Extract the EXACT phone number (look for phone/mobile/cell)
4. Extract location/address if present
5. Extract LinkedIn URL if present
6. If any field is not found, use null (not empty string, not placeholder)

Resume Text:
{resume_text}

Respond with ONLY valid JSON in this exact format:
{{
    "name": "John Michael Doe",
    "email": "john.doe@email.com",
    "phone": "+1-555-123-4567",
    "location": "San Francisco, CA",
    "linkedin": "linkedin.com/in/johndoe"
}}

If a field is not found in the resume, use null:
{{
    "name": "Jane Smith",
    "email": null,
    "phone": "+1-555-987-6543",
    "location": "New York, NY",
    "linkedin": null
}}"""
        
        try:
            response = self.model.generate_content(prompt)
            cleaned = self._clean_json_response(response.text)
            contact_info = json.loads(cleaned)
            
            # Validate and clean the data
            return {
                "name": self._clean_name(contact_info.get("name")),
                "email": self._clean_email(contact_info.get("email")),
                "phone": self._clean_phone(contact_info.get("phone")),
                "location": self._clean_text(contact_info.get("location")),
                "linkedin": self._clean_url(contact_info.get("linkedin"))
            }
        except Exception as e:
            print(f"Error extracting contact info: {e}")
            return {
                "name": None,
                "email": None,
                "phone": None,
                "location": None,
                "linkedin": None
            }
    
    def _clean_name(self, name: Any) -> str | None:
        """Clean and validate name."""
        if not name or name == "null" or str(name).lower() == "unknown":
            return None
        name = str(name).strip()
        # Remove common prefixes
        name = re.sub(r'^(Mr\.|Mrs\.|Ms\.|Dr\.|Prof\.)\s+', '', name, flags=re.IGNORECASE)
        return name if len(name) > 1 else None
    
    def _clean_email(self, email: Any) -> str | None:
        """Clean and validate email."""
        if not email or email == "null":
            return None
        email = str(email).strip().lower()
        # Basic email validation
        if re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            return email
        return None
    
    def _clean_phone(self, phone: Any) -> str | None:
        """Clean and validate phone number."""
        if not phone or phone == "null":
            return None
        phone = str(phone).strip()
        # Remove common phone number formatting but keep the digits and basic separators
        phone = re.sub(r'[^\d\s\-\+\(\)\.x]', '', phone)
        # Must have at least 10 digits
        digits = re.sub(r'\D', '', phone)
        if len(digits) >= 10:
            return phone
        return None
    
    def _clean_text(self, text: Any) -> str | None:
        """Clean general text field."""
        if not text or text == "null":
            return None
        text = str(text).strip()
        return text if len(text) > 0 else None
    
    def _clean_url(self, url: Any) -> str | None:
        """Clean and validate URL."""
        if not url or url == "null":
            return None
        url = str(url).strip()
        # Add https:// if missing
        if url and not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return url if len(url) > 10 else None
    
    def extract_with_fallback(self, resume_text: str, filename: str = "") -> Dict[str, Any]:
        """Extract contact info with fallback to filename for name.
        
        Args:
            resume_text: Full text from resume
            filename: Resume filename (used as fallback for name)
            
        Returns:
            Dict with contact information
        """
        contact_info = self.extract_contact_info(resume_text)
        
        # If name not found, try to extract from filename
        if not contact_info["name"] and filename:
            # Remove extension and common patterns
            name_from_file = filename.replace('.pdf', '').replace('_', ' ').replace('-', ' ')
            name_from_file = re.sub(r'(resume|cv|curriculum|vitae)', '', name_from_file, flags=re.IGNORECASE)
            name_from_file = name_from_file.strip()
            if len(name_from_file) > 2:
                contact_info["name"] = name_from_file.title()
        
        # If still no name, use "Unknown Candidate"
        if not contact_info["name"]:
            contact_info["name"] = "Unknown Candidate"
        
        return contact_info
