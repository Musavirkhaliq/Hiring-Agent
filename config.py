import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    UPLOAD_FOLDER = 'resumes'
    SECRET_KEY = os.getenv('SECRET_KEY', 'a_very_secret_key')