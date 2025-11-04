"""Test script to verify setup and configuration."""
import os
from dotenv import load_dotenv

def test_environment():
    """Test environment variables."""
    print("\n" + "=" * 60)
    print("TESTING ENVIRONMENT CONFIGURATION")
    print("=" * 60)
    
    load_dotenv()
    
    # Test Gemini API Key
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key:
        print("✓ GEMINI_API_KEY is set")
        print(f"  Key starts with: {gemini_key[:10]}...")
    else:
        print("✗ GEMINI_API_KEY is NOT set")
        print("  Please add it to your .env file")
    
    # Test Email Configuration
    print("\n" + "-" * 60)
    print("EMAIL CONFIGURATION (Optional)")
    print("-" * 60)
    
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    
    if sender_email and sender_password:
        print("✓ Email configuration is set")
        print(f"  Sender: {sender_email}")
        print(f"  SMTP Server: {os.getenv('SMTP_SERVER', 'smtp.gmail.com')}")
        print(f"  SMTP Port: {os.getenv('SMTP_PORT', '587')}")
    else:
        print("⚠ Email configuration is NOT set")
        print("  Email features will not work")
        print("  Add SENDER_EMAIL and SENDER_PASSWORD to .env to enable")
    
    # Test Company Information
    print("\n" + "-" * 60)
    print("COMPANY INFORMATION (Optional)")
    print("-" * 60)
    
    company_name = os.getenv("COMPANY_NAME")
    if company_name:
        print("✓ Company information is set")
        print(f"  Company: {company_name}")
        print(f"  Address: {os.getenv('COMPANY_ADDRESS', 'Not set')}")
        print(f"  HR Name: {os.getenv('HR_NAME', 'Not set')}")
    else:
        print("⚠ Company information is NOT set")
        print("  Default values will be used in offer letters")

def test_dependencies():
    """Test required dependencies."""
    print("\n" + "=" * 60)
    print("TESTING DEPENDENCIES")
    print("=" * 60)
    
    dependencies = [
        ("google.generativeai", "Google Gemini AI"),
        ("flask", "Flask Web Framework"),
        ("PyPDF2", "PDF Processing"),
        ("openpyxl", "Excel Export"),
        ("pandas", "Data Processing"),
        ("dotenv", "Environment Variables")
    ]
    
    all_installed = True
    
    for module_name, description in dependencies:
        try:
            __import__(module_name)
            print(f"✓ {description} ({module_name})")
        except ImportError:
            print(f"✗ {description} ({module_name}) - NOT INSTALLED")
            all_installed = False
    
    if not all_installed:
        print("\n⚠ Some dependencies are missing!")
        print("  Run: pip install -r requirements.txt")
    else:
        print("\n✓ All dependencies are installed!")

def test_directories():
    """Test required directories."""
    print("\n" + "=" * 60)
    print("TESTING DIRECTORIES")
    print("=" * 60)
    
    directories = [
        ("resumes", "Resume storage"),
        ("templates", "HTML templates"),
        ("services", "Service modules"),
        ("static", "Static files")
    ]
    
    for dir_name, description in directories:
        if os.path.exists(dir_name):
            print(f"✓ {description} ({dir_name}/)")
        else:
            print(f"⚠ {description} ({dir_name}/) - NOT FOUND")
            if dir_name == "resumes":
                print("  Creating resumes directory...")
                os.makedirs(dir_name, exist_ok=True)

def test_gemini_connection():
    """Test Gemini API connection."""
    print("\n" + "=" * 60)
    print("TESTING GEMINI API CONNECTION")
    print("=" * 60)
    
    try:
        import google.generativeai as genai
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("✗ Cannot test - GEMINI_API_KEY not set")
            return
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        print("Testing API with a simple query...")
        response = model.generate_content("Say 'API connection successful' if you can read this.")
        
        if response and response.text:
            print("✓ Gemini API connection successful!")
            print(f"  Response: {response.text[:100]}...")
        else:
            print("⚠ API responded but with unexpected format")
            
    except Exception as e:
        print(f"✗ Gemini API connection failed: {e}")
        print("  Check your API key and internet connection")

def test_email_connection():
    """Test email SMTP connection."""
    print("\n" + "=" * 60)
    print("TESTING EMAIL CONNECTION")
    print("=" * 60)
    
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    
    if not sender_email or not sender_password:
        print("⚠ Email not configured - skipping test")
        return
    
    try:
        import smtplib
        
        smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        smtp_port = int(os.getenv("SMTP_PORT", "587"))
        
        print(f"Connecting to {smtp_server}:{smtp_port}...")
        
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            print("✓ Email SMTP connection successful!")
            print("  You can send emails to candidates")
            
    except Exception as e:
        print(f"✗ Email connection failed: {e}")
        print("  Check your email credentials and SMTP settings")
        print("  For Gmail, ensure you're using an App Password")

def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("COMPLETE HIRING AGENT - SETUP TEST")
    print("=" * 60)
    
    test_environment()
    test_dependencies()
    test_directories()
    test_gemini_connection()
    test_email_connection()
    
    print("\n" + "=" * 60)
    print("TEST COMPLETE")
    print("=" * 60)
    print("\nNext Steps:")
    print("1. Fix any issues marked with ✗")
    print("2. Configure optional features marked with ⚠")
    print("3. Run: python app.py")
    print("4. Open: http://localhost:5003")
    print("\nFor help, see QUICK_START.md or HIRING_GUIDE.md")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    main()
