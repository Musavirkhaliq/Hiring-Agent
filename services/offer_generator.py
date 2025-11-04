"""Generate offer letters for selected candidates."""
from datetime import datetime
from typing import Dict, Any
import os


class OfferLetterGenerator:
    """Generate professional offer letters."""
    
    def __init__(self):
        """Initialize offer letter generator."""
        self.company_name = os.getenv("COMPANY_NAME", "Our Company")
        self.company_address = os.getenv("COMPANY_ADDRESS", "123 Business St, City, State 12345")
        self.hr_name = os.getenv("HR_NAME", "HR Manager")
        self.hr_title = os.getenv("HR_TITLE", "Human Resources Manager")
    
    def generate_offer_letter(self, candidate_name: str, position: str, 
                            salary: str, start_date: str, benefits: str = "",
                            output_path: str = "offer_letters") -> str:
        """Generate an offer letter and save as text file."""
        
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        
        today = datetime.now().strftime("%B %d, %Y")
        
        benefits_section = ""
        if benefits:
            benefits_section = f"""
Benefits:
{benefits}
"""
        
        letter_content = f"""
{self.company_name}
{self.company_address}

{today}

Dear {candidate_name},

We are pleased to offer you the position of {position} at {self.company_name}. We believe your skills and experience will be a valuable addition to our team.

OFFER DETAILS:

Position: {position}
Salary: {salary}
Start Date: {start_date}
{benefits_section}

This offer is contingent upon:
- Successful completion of background check
- Verification of employment eligibility
- Signing of company policies and agreements

Please indicate your acceptance of this offer by signing and returning this letter by {self._get_response_deadline()}.

We are excited about the prospect of you joining our team and look forward to your positive response.

If you have any questions regarding this offer, please don't hesitate to contact us.

Sincerely,

{self.hr_name}
{self.hr_title}
{self.company_name}


ACCEPTANCE:

I, {candidate_name}, accept the above offer of employment.

Signature: _______________________     Date: _______________________
"""
        
        filename = f"{candidate_name.replace(' ', '_')}_offer_letter_{datetime.now().strftime('%Y%m%d')}.txt"
        filepath = os.path.join(output_path, filename)
        
        with open(filepath, 'w') as f:
            f.write(letter_content)
        
        return filepath
    
    def _get_response_deadline(self) -> str:
        """Get response deadline (7 days from now)."""
        from datetime import timedelta
        deadline = datetime.now() + timedelta(days=7)
        return deadline.strftime("%B %d, %Y")
