"""
Business logic for service/contract operations
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, timedelta
from app.models.service import Service, ServiceStatus
from app.models.vendor import Vendor
from app.schemas.service import ServiceCreate, ServiceUpdate, ServiceStatusUpdate
from app.config import settings

def get_services_expiring_soon(db: Session, days: int = None) -> List[Service]:
    """Get services expiring within specified days"""
    if days is None:
        days = settings.REMINDER_DAYS
    
    today = date.today()
    threshold = today + timedelta(days=days)
    
    return db.query(Service).filter(
        Service.expiry_date >= today,
        Service.expiry_date <= threshold,
        Service.status == ServiceStatus.ACTIVE
    ).all()

def get_services_payment_due(db: Session, days: int = None) -> List[Service]:
    """Get services with payment due within specified days"""
    if days is None:
        days = settings.REMINDER_DAYS
    
    today = date.today()
    threshold = today + timedelta(days=days)
    
    return db.query(Service).filter(
        Service.payment_due_date >= today,
        Service.payment_due_date <= threshold
    ).all()

def get_overdue_services(db: Session) -> List[Service]:
    """Get services with overdue payments"""
    today = date.today()
    return db.query(Service).filter(
        Service.payment_due_date < today,
        Service.status != ServiceStatus.COMPLETED
    ).all()

def update_service_status(db: Session, service_id: int, status_update: ServiceStatusUpdate) -> Optional[Service]:
    """Update service status"""
    db_service = db.query(Service).filter(Service.id == service_id).first()
    if not db_service:
        return None
    
    db_service.status = ServiceStatus(status_update.status)
    db.commit()
    db.refresh(db_service)
    return db_service

def get_service(db: Session, service_id: int) -> Optional[Service]:
    """Get service by ID"""
    return db.query(Service).filter(Service.id == service_id).first()

def create_service(db: Session, service: ServiceCreate) -> Service:
    """Create a new service"""
    # Verify vendor exists
    vendor = db.query(Vendor).filter(Vendor.id == service.vendor_id).first()
    if not vendor:
        raise ValueError(f"Vendor with ID {service.vendor_id} not found")
    
    db_service = Service(
        service_name=service.service_name,
        start_date=service.start_date,
        expiry_date=service.expiry_date,
        payment_due_date=service.payment_due_date,
        amount=service.amount,
        status=ServiceStatus(service.status),
        vendor_id=service.vendor_id
    )
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return db_service

def update_service(db: Session, service_id: int, service_update: ServiceUpdate) -> Optional[Service]:
    """Update service details"""
    db_service = get_service(db, service_id)
    if not db_service:
        return None
    
    update_data = service_update.dict(exclude_unset=True)
    if "status" in update_data:
        update_data["status"] = ServiceStatus(update_data["status"])
    
    for field, value in update_data.items():
        setattr(db_service, field, value)
    
    db.commit()
    db.refresh(db_service)
    return db_service

def delete_service(db: Session, service_id: int) -> bool:
    """Delete a service"""
    db_service = get_service(db, service_id)
    if not db_service:
        return False
    
    db.delete(db_service)
    db.commit()
    return True

