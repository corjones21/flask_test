from flask import Flask, request, jsonify
import smtplib
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv
load_dotenv()


app = Flask(__name__)

# -----------------------------
# Email configuration (SMTP)
# -----------------------------
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
TO_EMAIL = os.getenv("TO_EMAIL", "corjones21@gmail.com,Fernando.gc215@gmail.com")



# -----------------------------
# Helper: Send Email
# -----------------------------
def send_email(subject, body):
    print('email triggered')
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = SMTP_USERNAME
    msg['To'] = TO_EMAIL

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, SMTP_PASSWORD)
            server.sendmail(SMTP_USERNAME, TO_EMAIL, msg.as_string())
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False


# -----------------------------
# TradingView Webhook Endpoint
# -----------------------------
@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json

    if not data:
        return jsonify({"error": "Invalid webhook payload"}), 400

    message = f"TradingView Webhook Triggered:\n{data}"

    # Send email
    email_success = send_email("TradingView Alert", message)


    return jsonify({
        "email_sent": email_success
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
    # Send email

