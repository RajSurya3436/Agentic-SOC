import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "your.secondary@gmail.com"
SENDER_APP_PASSWORD = "your_16_char_app_password"
RECEIVER_EMAIL = "any.other@gmail.com"

def send_alert_email(alert_id, severity, summary, action):
    subject = f"[SOC ALERT] {severity} severity - {alert_id}"
    body = f"""
SOC Alert Notification
======================
Alert ID  : {alert_id}
Severity  : {severity}
Summary   : {summary}
Action    : {action}
"""
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login("steelhammer32@gmail.com", "bhnqaqufnvbbycah")
        server.sendmail("steelhammer32@gmail.com", "rajsuryav22@gmail.com", msg.as_string())

    print(f"Email sent for {alert_id}!")

if __name__ == "__main__":
    send_alert_email("ALT001", "HIGH", "Multiple failed SSH logins from 192.168.1.10", "Block IP immediately")