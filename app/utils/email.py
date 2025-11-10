"""
Email notification utilities
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List
from app.config import settings
from app.models.service import Service

def send_email(to_email: str, subject: str, body: str) -> bool:
    """
    Send email notification via SMTP
    Returns True if successful, False otherwise
    """
    try:
        if not settings.SMTP_USER or not settings.SMTP_PASSWORD:
            print(f"SMTP not configured. Would send email to {to_email}: {subject}")
            return False
        
        msg = MIMEMultipart()
        msg['From'] = settings.SMTP_FROM_EMAIL
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))
        
        server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT)
        server.starttls()
        server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Error sending email: {str(e)}")
        return False

def send_expiry_reminder(service: Service) -> bool:
    """Send reminder email for expiring service"""
    subject = f"Service Expiring Soon: {service.service_name}"
    body = f"""
    <html>
        <body>
            <h2>Service Expiring Soon</h2>
            <p>Dear {service.vendor.contact_person},</p>
            <p>This is a reminder that your service <strong>{service.service_name}</strong> 
            with vendor <strong>{service.vendor.name}</strong> is expiring on 
            <strong>{service.expiry_date}</strong>.</p>
            <p>Please take necessary action to renew or extend the service.</p>
            <br>
            <p>Best regards,<br>Vendor Management System</p>
        </body>
    </html>
    """
    return send_email(service.vendor.email, subject, body)

def send_payment_due_reminder(service: Service) -> bool:
    """Send reminder email for payment due"""
    subject = f"Payment Due Soon: {service.service_name}"
    body = f"""
    <html>
        <body>
            <h2>Payment Due Soon</h2>
            <p>Dear {service.vendor.contact_person},</p>
            <p>This is a reminder that payment for service <strong>{service.service_name}</strong> 
            with vendor <strong>{service.vendor.name}</strong> is due on 
            <strong>{service.payment_due_date}</strong>.</p>
            <p>Amount: <strong>${service.amount}</strong></p>
            <p>Please ensure payment is processed before the due date.</p>
            <br>
            <p>Best regards,<br>Vendor Management System</p>
        </body>
    </html>
    """
    return send_email(service.vendor.email, subject, body)

def send_overdue_payment_reminder(service: Service) -> bool:
    """Send reminder email for overdue payment"""
    subject = f"URGENT: Overdue Payment - {service.service_name}"
    body = f"""
    <html>
        <body>
            <h2 style="color: red;">Overdue Payment</h2>
            <p>Dear {service.vendor.contact_person},</p>
            <p><strong>URGENT:</strong> Payment for service <strong>{service.service_name}</strong> 
            with vendor <strong>{service.vendor.name}</strong> is <strong>OVERDUE</strong>.</p>
            <p>Due Date: <strong>{service.payment_due_date}</strong></p>
            <p>Amount: <strong>${service.amount}</strong></p>
            <p>Please process payment immediately.</p>
            <br>
            <p>Best regards,<br>Vendor Management System</p>
        </body>
    </html>
    """
    return send_email(service.vendor.email, subject, body)

