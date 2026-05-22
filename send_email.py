"""
DocuMindAI - SMTP Email Utility

Sends a simple announcement email to users stored in MongoDB. The signup flow
in app.py uses the same SMTP environment variables for OTP delivery.
"""

import os
import smtplib
import ssl
import time
from email.message import EmailMessage

from dotenv import load_dotenv
from pymongo import MongoClient

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

MONGODB_URI = os.getenv("MONGODB_URI")
SMTP_SERVER = os.getenv("SMTP_SERVER")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
SMTP_SENDER = os.getenv("SMTP_SENDER") or SMTP_USERNAME

if not all(
    [MONGODB_URI, SMTP_SERVER, SMTP_PORT, SMTP_USERNAME, SMTP_PASSWORD, SMTP_SENDER]
):
    raise ValueError("Missing MongoDB or SMTP configuration in .env file")


def send_email(recipient, subject, body):
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = SMTP_SENDER
    message["To"] = recipient
    message.set_content(body)

    context = ssl.create_default_context()
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT, timeout=20) as smtp:
        smtp.starttls(context=context)
        smtp.login(SMTP_USERNAME, SMTP_PASSWORD)
        smtp.send_message(message)


def send_emails_to_all_users(
    subject="DocuMindAI update", body="Hello from DocuMindAI."
):
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    database = client.get_default_database()
    users = list(database.users.find({}, {"email": 1, "_id": 0}))

    success_count = 0
    error_count = 0
    for user in users:
        email = user.get("email")
        if not email:
            continue
        try:
            send_email(email, subject, body)
            print(f"Email sent successfully to {email}")
            success_count += 1
            time.sleep(0.5)
        except Exception as e:
            print(f"Error sending email to {email}: {str(e)}")
            error_count += 1

    print(f"\nSummary: {success_count} emails sent successfully, {error_count} failed.")


if __name__ == "__main__":
    send_emails_to_all_users()
