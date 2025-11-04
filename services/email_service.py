"""Email service for sending notifications to candidates."""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from typing import List, Optional
import os
from datetime import datetime


class EmailService:
    """Service for sending emails to candidates."""
    
    def __init__(self):
        """Initialize email service with SMTP configuration."""
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.sender_email = os.getenv("SENDER_EMAIL")
        self.sender_password = os.getenv("SENDER_PASSWORD")
        self.company_name = os.getenv("COMPANY_NAME", "Our Company")
        
        if not self.sender_email or not self.sender_password:
            raise ValueError("SENDER_EMAIL and SENDER_PASSWORD must be set in environment variables")
    
    def _send_email(self, to_email: str, subject: str, body: str, attachments: Optional[List[str]] = None) -> bool:
        """Send an email with optional attachments."""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = to_email
            msg['Subject'] = subject
            
            msg.attach(MIMEText(body, 'html'))
            
            # Add attachments if provided
            if attachments:
                for filepath in attachments:
                    if os.path.exists(filepath):
                        with open(filepath, 'rb') as f:
                            attachment = MIMEApplication(f.read())
                            attachment.add_header('Content-Disposition', 'attachment', 
                                                filename=os.path.basename(filepath))
                            msg.attach(attachment)
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            
            return True
        except Exception as e:
            print(f"Failed to send email to {to_email}: {e}")
            return False
    
    def send_application_received(self, candidate_email: str, candidate_name: str) -> bool:
        """Send confirmation email when application is received."""
        subject = f"Application Received - {self.company_name}"
        body = f"""
        <html>
        <body>
            <h2>Dear {candidate_name},</h2>
            <p>Thank you for applying to {self.company_name}!</p>
            <p>We have received your application and our team is currently reviewing it.</p>
            <p>We will get back to you within 5-7 business days with an update on your application status.</p>
            <br>
            <p>Best regards,</p>
            <p><strong>{self.company_name} Hiring Team</strong></p>
        </body>
        </html>
        """
        return self._send_email(candidate_email, subject, body)
    
    def send_interview_invitation(self, candidate_email: str, candidate_name: str, 
                                  interview_date: str, interview_time: str, 
                                  interview_link: str, position: str) -> bool:
        """Send interview invitation email."""
        subject = f"Interview Invitation - {position} at {self.company_name}"
        body = f"""
        <html>
        <body>
            <h2>Dear {candidate_name},</h2>
            <p>Congratulations! We are pleased to invite you for an interview for the <strong>{position}</strong> position at {self.company_name}.</p>
            
            <h3>Interview Details:</h3>
            <ul>
                <li><strong>Date:</strong> {interview_date}</li>
                <li><strong>Time:</strong> {interview_time}</li>
                <li><strong>Interview Link:</strong> <a href="{interview_link}">{interview_link}</a></li>
            </ul>
            
            <p>Please confirm your availability by replying to this email.</p>
            <p>If you have any questions or need to reschedule, please let us know as soon as possible.</p>
            
            <br>
            <p>We look forward to speaking with you!</p>
            <p>Best regards,</p>
            <p><strong>{self.company_name} Hiring Team</strong></p>
        </body>
        </html>
        """
        return self._send_email(candidate_email, subject, body)
    
    def send_offer_letter(self, candidate_email: str, candidate_name: str, 
                         position: str, salary: str, start_date: str, 
                         offer_letter_path: Optional[str] = None) -> bool:
        """Send job offer letter."""
        subject = f"Job Offer - {position} at {self.company_name}"
        body = f"""
        <html>
        <body>
            <h2>Dear {candidate_name},</h2>
            <p>We are delighted to offer you the position of <strong>{position}</strong> at {self.company_name}!</p>
            
            <h3>Offer Details:</h3>
            <ul>
                <li><strong>Position:</strong> {position}</li>
                <li><strong>Salary:</strong> {salary}</li>
                <li><strong>Start Date:</strong> {start_date}</li>
            </ul>
            
            <p>Please find the detailed offer letter attached to this email.</p>
            <p>We would appreciate if you could review the offer and respond within 7 days.</p>
            
            <p>If you have any questions, please don't hesitate to reach out.</p>
            
            <br>
            <p>We are excited to have you join our team!</p>
            <p>Best regards,</p>
            <p><strong>{self.company_name} Hiring Team</strong></p>
        </body>
        </html>
        """
        attachments = [offer_letter_path] if offer_letter_path else None
        return self._send_email(candidate_email, subject, body, attachments)
    
    def send_rejection_email(self, candidate_email: str, candidate_name: str, 
                           position: str, personalized_feedback: Optional[str] = None) -> bool:
        """Send rejection email with optional feedback."""
        subject = f"Application Update - {position} at {self.company_name}"
        
        feedback_section = ""
        if personalized_feedback:
            feedback_section = f"""
            <p><strong>Feedback:</strong></p>
            <p>{personalized_feedback}</p>
            """
        
        body = f"""
        <html>
        <body>
            <h2>Dear {candidate_name},</h2>
            <p>Thank you for your interest in the <strong>{position}</strong> position at {self.company_name} and for taking the time to apply.</p>
            
            <p>After careful consideration, we have decided to move forward with other candidates whose qualifications more closely match our current needs.</p>
            
            {feedback_section}
            
            <p>We appreciate your interest in {self.company_name} and encourage you to apply for future opportunities that match your skills and experience.</p>
            
            <p>We wish you all the best in your job search and future career endeavors.</p>
            
            <br>
            <p>Best regards,</p>
            <p><strong>{self.company_name} Hiring Team</strong></p>
        </body>
        </html>
        """
        return self._send_email(candidate_email, subject, body)
    
    def send_status_update(self, candidate_email: str, candidate_name: str, 
                          status: str, message: str) -> bool:
        """Send general status update email."""
        subject = f"Application Status Update - {self.company_name}"
        body = f"""
        <html>
        <body>
            <h2>Dear {candidate_name},</h2>
            <p>We wanted to update you on the status of your application with {self.company_name}.</p>
            
            <p><strong>Current Status:</strong> {status}</p>
            
            <p>{message}</p>
            
            <br>
            <p>Best regards,</p>
            <p><strong>{self.company_name} Hiring Team</strong></p>
        </body>
        </html>
        """
        return self._send_email(candidate_email, subject, body)
