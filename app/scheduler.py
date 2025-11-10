"""
Scheduled jobs for auto reminders
"""
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from app.database import SessionLocal
from app.services.service_service import (
    get_services_expiring_soon,
    get_services_payment_due,
    get_overdue_services
)
from app.utils.email import (
    send_expiry_reminder,
    send_payment_due_reminder,
    send_overdue_payment_reminder
)
from app.config import settings
from datetime import date

scheduler = BackgroundScheduler()

def check_and_send_reminders():
    """Check for expiring services and payment due services, send email reminders"""
    db = SessionLocal()
    try:
        # Get services expiring soon
        expiring_services = get_services_expiring_soon(db)
        for service in expiring_services:
            try:
                send_expiry_reminder(service)
                print(f"Sent expiry reminder for service {service.id}: {service.service_name}")
            except Exception as e:
                print(f"Error sending expiry reminder for service {service.id}: {str(e)}")
        
        # Get services with payment due soon (not overdue)
        payment_due_services = get_services_payment_due(db)
        overdue_services = get_overdue_services(db)
        overdue_service_ids = {s.id for s in overdue_services}
        
        for service in payment_due_services:
            if service.id not in overdue_service_ids:
                try:
                    send_payment_due_reminder(service)
                    print(f"Sent payment due reminder for service {service.id}: {service.service_name}")
                except Exception as e:
                    print(f"Error sending payment due reminder for service {service.id}: {str(e)}")
        
        # Get overdue services
        for service in overdue_services:
            try:
                send_overdue_payment_reminder(service)
                print(f"Sent overdue payment reminder for service {service.id}: {service.service_name}")
            except Exception as e:
                print(f"Error sending overdue payment reminder for service {service.id}: {str(e)}")
        
        print(f"Reminder check completed at {date.today()}")
    finally:
        db.close()

# Schedule job to run daily at 9:00 AM
scheduler.add_job(
    check_and_send_reminders,
    trigger=CronTrigger(hour=9, minute=0),
    id='daily_reminder_check',
    name='Daily reminder check for expiring services and payment due',
    replace_existing=True
)

