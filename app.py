import os
import smtplib
from email.message import EmailMessage
from flask import Flask, render_template, request
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

def send_email(profile):
    msg = EmailMessage()
    msg.set_content(f"Someone visited your {profile} profile!")
    msg['Subject'] = f'Profile Visit Notification: {profile.capitalize()}'
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = RECEIVER_EMAIL
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)
    except Exception as e:
        print(f"Failed to send email: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/visit/<profile>', methods=['POST'])
def visit(profile):
    if profile in ["github", "linkedin"]:
        send_email(profile)
        return "OK", 200
    return "Invalid profile", 400

if __name__ == '__main__':
    app.run(debug=True)