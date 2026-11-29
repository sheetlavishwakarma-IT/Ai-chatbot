"""
services/email_service.py
=========================
Handles sending OTP and notification emails via SMTP (e.g. Gmail / Outlook / Custom SMTP)
with a beautifully formatted HTML template for Goel Institute of Technology & Management.
"""
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def get_otp_html_template(otp_code: str, recipient_email: str) -> str:
    """Returns a rich, professional HTML email template for Goel Institute admin OTP."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>GITM Admin Portal OTP Verification</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      background-color: #f1f5f9;
      margin: 0;
      padding: 24px;
      color: #0f172a;
    }}
    .email-container {{
      max-width: 560px;
      margin: 0 auto;
      background: #ffffff;
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 4px 20px rgba(15, 23, 42, 0.08);
      border: 1px solid #e2e8f0;
    }}
    .email-header {{
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
      color: #ffffff;
      padding: 32px 24px;
      text-align: center;
    }}
    .college-name {{
      font-size: 20px;
      font-weight: 700;
      letter-spacing: -0.02em;
      margin: 0 0 6px;
    }}
    .college-subtitle {{
      font-size: 13px;
      color: #cbd5e1;
      margin: 0;
    }}
    .email-body {{
      padding: 32px 28px;
    }}
    .greeting {{
      font-size: 16px;
      font-weight: 600;
      color: #1e293b;
      margin-bottom: 12px;
    }}
    .intro-text {{
      font-size: 14.5px;
      line-height: 1.6;
      color: #475569;
      margin-bottom: 24px;
    }}
    .otp-card {{
      background: #f8fafc;
      border: 2px dashed #7c3aed;
      border-radius: 12px;
      padding: 20px;
      text-align: center;
      margin: 24px 0;
    }}
    .otp-label {{
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: #7c3aed;
      margin-bottom: 8px;
    }}
    .otp-number {{
      font-family: 'Courier New', Courier, monospace;
      font-size: 34px;
      font-weight: 800;
      letter-spacing: 10px;
      color: #0f172a;
      margin: 0;
    }}
    .warning-text {{
      font-size: 12.5px;
      color: #64748b;
      line-height: 1.5;
      background: #fef3c7;
      border-left: 4px solid #f59e0b;
      padding: 10px 14px;
      border-radius: 6px;
      margin-top: 20px;
    }}
    .email-footer {{
      background: #f8fafc;
      padding: 20px;
      text-align: center;
      border-top: 1px solid #e2e8f0;
      font-size: 12px;
      color: #94a3b8;
    }}
  </style>
</head>
<body>
  <div class="email-container">
    <div class="email-header">
      <div class="college-name">Goel Institute of Technology & Management</div>
      <div class="college-subtitle">Lucknow, Uttar Pradesh • AKTU Code: 360</div>
    </div>
    <div class="email-body">
      <div class="greeting">Hello Admin,</div>
      <div class="intro-text">
        You requested a one-time verification code (OTP) to log in and set up your password for the <b>GITM Admin Management Portal</b>.
      </div>
      
      <div class="otp-card">
        <div class="otp-label">Your One-Time Password (OTP)</div>
        <div class="otp-number">{otp_code}</div>
      </div>

      <div class="warning-text">
        ⏰ <b>Validity:</b> This OTP is valid for <b>10 minutes</b>. Never share this code or your login credentials with anyone.
      </div>
      
      <p style="font-size: 13px; color: #64748b; margin-top: 20px;">
        Once verified, you will be prompted to create your secure password and access the admin dashboard.
      </p>
    </div>
    <div class="email-footer">
      Goel Group of Institutions • Faizabad Road, Near Indira Canal, Lucknow, UP – 226028<br>
      Automated System Message • Please do not reply directly to this email.
    </div>
  </div>
</body>
</html>"""


def send_otp_email(recipient_email: str, otp_code: str) -> dict:
    """
    Sends an OTP verification email to the recipient.
    Reads SMTP settings from environment variables.
    """
    mail_server = os.environ.get("MAIL_SERVER", "smtp.gmail.com")
    mail_port = int(os.environ.get("MAIL_PORT", 587))
    mail_username = os.environ.get("MAIL_USERNAME", "")
    mail_password = os.environ.get("MAIL_PASSWORD", "")
    mail_use_tls = os.environ.get("MAIL_USE_TLS", "True").lower() in ("true", "1")
    sender = os.environ.get("MAIL_DEFAULT_SENDER", mail_username or "GITM Admin <admin@goel.edu.in>")

    # Prepare MIME Message
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Your GITM Admin Portal Login OTP: {otp_code}"
    msg["From"] = sender
    msg["To"] = recipient_email

    plain_text = f"Your Goel Institute Admin Portal Login OTP is: {otp_code}. Valid for 10 minutes."
    html_text = get_otp_html_template(otp_code, recipient_email)

    msg.attach(MIMEText(plain_text, "plain"))
    msg.attach(MIMEText(html_text, "html"))

    # If SMTP credentials are configured, send the real email!
    if mail_username and mail_password:
        try:
            with smtplib.SMTP(mail_server, mail_port, timeout=12) as server:
                if mail_use_tls:
                    server.starttls()
                server.login(mail_username, mail_password)
                server.sendmail(sender, [recipient_email], msg.as_string())
            print(f"[EMAIL SERVICE] Successfully sent OTP email to {recipient_email}")
            return {
                "success": True,
                "sent_real_email": True,
                "message": f"OTP successfully sent to {recipient_email}!"
            }
        except Exception as e:
            print(f"[EMAIL SERVICE] SMTP Error: {e}")
            # Fall back to simulated email with clear log
            return {
                "success": True,
                "sent_real_email": False,
                "dev_otp": otp_code,
                "error": str(e),
                "message": f"OTP generated! (SMTP delivery error: {e}. For testing, OTP is {otp_code})"
            }
    else:
        # SMTP credentials not yet provided in .env
        print(f"[EMAIL SERVICE] Local/Dev Mode - Generated OTP for {recipient_email}: {otp_code}")
        return {
            "success": True,
            "sent_real_email": False,
            "dev_otp": otp_code,
            "message": f"OTP generated! (To send real emails, set MAIL_USERNAME & MAIL_PASSWORD in .env. For quick testing, OTP is: {otp_code})"
        }
