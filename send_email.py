import os, smtplib, ssl
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader, select_autoescape

# Load environment variables from .env file
load_dotenv()

# SMTP / Email config from environment variables
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "0"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
SMTP_USE_SSL = os.getenv("SMTP_USE_SSL", "false").lower() == "true"
SMTP_USE_TLS = os.getenv("SMTP_USE_TLS", "false").lower() == "true"

EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

def render_html_from_template(subject, alerts):
    # Render HTML email using Jinja2 template in templates/email_alert.html
    templates_dir = os.path.join(os.path.dirname(__file__), "templates")
    env = Environment(
        loader=FileSystemLoader(templates_dir),
        autoescape=select_autoescape(["html", "xml"]),
    )
    tpl = env.get_template("email_alert.html")
    return tpl.render(subject=subject, generated=datetime.now().strftime("%Y-%m-%d %H:%M"), alerts=alerts)

def send_email(alerts):
    # Send a nicely formatted HTML (falls back to plain text in case of failure).
    if not alerts:
        return

    # Ensure SMTP/config present
    if not (SMTP_HOST and SMTP_PORT and EMAIL_SENDER and EMAIL_RECEIVER):
        print("Email not configured (missing SMTP_HOST/SMTP_PORT or sender/receiver). Printing alerts instead.")
        print("\n".join(alerts))
        return

    subject = f"ShopWatch Alerts — {len(alerts)} update(s) detected"
    plain_body = "\n".join(alerts)

    # Render HTML using template
    try:
        html_body = render_html_from_template(subject, alerts)
    except Exception as e:
        print(f"Template render failed: {e}. Falling back to plain text email.")
        html_body = None

    # Create multipart/alternative message
    msg = MIMEMultipart("alternative")
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg["Subject"] = subject
    msg.attach(MIMEText(plain_body, "plain"))
    if html_body:
        msg.attach(MIMEText(html_body, "html"))

    try:
        if SMTP_USE_SSL:
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
                if SMTP_USER and SMTP_PASS:
                    server.login(SMTP_USER, SMTP_PASS)
                server.send_message(msg)
        else:
            with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as server:
                if SMTP_USE_TLS:
                    server.starttls(context=ssl.create_default_context())
                if SMTP_USER and SMTP_PASS:
                    server.login(SMTP_USER, SMTP_PASS)
                server.send_message(msg)

        print(f"Email sent to {EMAIL_RECEIVER} via {SMTP_HOST}:{SMTP_PORT}")
    except Exception as e:
        print(f"Failed to send email: {e}")
        print("Alerts:\n" + plain_body)