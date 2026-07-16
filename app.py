import os
from dotenv import load_dotenv   # NEW LINE
from flask import Flask, render_template

load_dotenv()                     # NEW LINE - loads .env file

# ---------- CONFIGURATION (Strict Rule #6) ----------
class Config:
    # No default fallback – SECRET_KEY must be set in .env
    SECRET_KEY = os.environ.get('SECRET_KEY')
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() in ('true', '1', 't')
    
    @staticmethod
    def init_app(app):
        """Raise a clear error if SECRET_KEY is missing (safety for beginners)."""
        if not app.config['SECRET_KEY']:
            raise ValueError(
                "SECRET_KEY is not set. Please add it to your .env file."
            )

# ... rest of your code (app = Flask(__name__) etc.)