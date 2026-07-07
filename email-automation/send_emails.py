"""
Reads a list of people from a CSV and sends each of them a mail-merge style
message over SMTP, dropping their name into the template. Good for newsletters,
event invites, or reminders to your own contacts.

Getting set up (Gmail shown here):
  1. Turn on 2-factor authentication for your Google account.
  2. Generate an App Password: https://myaccount.google.com/apppasswords
  3. Put your credentials in the environment (never hard-code them):
       export EMAIL_ADDRESS="you@gmail.com"
       export EMAIL_PASSWORD="your-app-password"
  4. Fill in recipients.csv (columns: name,email) and run the script.
"""
import csv
import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
RECIPIENTS_FILE = Path(__file__).parent / "recipients.csv"

SUBJECT = "Hello from Python!"
BODY_TEMPLATE = """Hi {name},

This email was sent automatically using Python's smtplib.
Have a great day!

— {sender}
"""


def load_recipients():
    if not RECIPIENTS_FILE.exists():
        RECIPIENTS_FILE.write_text("name,email\nTest User,test@example.com\n")
        sys.exit(f"Created sample {RECIPIENTS_FILE.name} — edit it and run again.")
    with open(RECIPIENTS_FILE) as f:
        return list(csv.DictReader(f))


def main():
    sender = os.environ.get("EMAIL_ADDRESS")
    password = os.environ.get("EMAIL_PASSWORD")
    if not sender or not password:
        sys.exit("Set EMAIL_ADDRESS and EMAIL_PASSWORD environment variables first.")

    recipients = load_recipients()
    print(f"Sending to {len(recipients)} recipients...")

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(sender, password)
        for person in recipients:
            message = EmailMessage()
            message["From"] = sender
            message["To"] = person["email"]
            message["Subject"] = SUBJECT
            message.set_content(BODY_TEMPLATE.format(name=person["name"], sender=sender))
            server.send_message(message)
            print(f"  ✅ sent to {person['name']} <{person['email']}>")

    print("Done!")


if __name__ == "__main__":
    main()
