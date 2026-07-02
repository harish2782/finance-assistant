import os

class Config:
    # Secret key for session security (usually loaded from env)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-finance-assistant-12938'
    
    # Database configuration
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'finance.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
