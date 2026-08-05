import os
from dotenv import load_dotenv
from flask import Flask, render_template

# Load environment variables from .env file
load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() in ('true', '1', 't')

    @staticmethod
    def init_app(app):
        if not app.config['SECRET_KEY']:
            raise ValueError("SECRET_KEY is not set. Please add it to your .env file.")

# Create Flask app instance
app = Flask(__name__)

# For Vercel: Set template folder path explicitly (optional but good practice)
# If templates are in the root folder, this handles path correctly
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
app.template_folder = template_dir

# Load configuration
app.config.from_object(Config)
Config.init_app(app)

@app.route('/')
def home():
    shop_data = {
        'years': 22,
        'machines': ['2 Mazak Mills', '2 Mazak Lathes', '1 Litz Mill'],
        'specialties': ['Short Production', 'Prototypes'],
        'service_area': 'Orange County & Los Angeles County'
    }
    return render_template('index.html', data=shop_data)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# This is required for Vercel to run the app
# The variable must be named 'app' for Vercel's Python runtime
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=app.config['DEBUG'])