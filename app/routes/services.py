"""
Service/Contract routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.utils.auth import get_current_user
from app.schemas.service import ServiceResponse, ServiceStatusUpdate
from app.services.service_service import (
    get_services_expiring_soon,
    get_services_payment_due,
    update_service_status
)

router = APIRouter()

@router.get("/expiring-soon", response_model=dict, status_code=status.HTTP_200_OK)
def get_expiring_services(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get list of all services expiring within the next 15 days
    Returns services with color codes (yellow for expiring soon)
    """
    from datetime import date
    
    services = get_services_expiring_soon(db)
    
    result = []
    for service in services:
        days_until_expiry = (service.expiry_date - date.today()).days
        result.append({
            "id": service.id,
            "service_name": service.service_name,
            "vendor_id": service.vendor_id,
            "vendor_name": service.vendor.name,
            "expiry_date": service.expiry_date.isoformat(),
            "amount": float(service.amount),
            "status": service.status.value,
            "color_code": "yellow",  # Yellow for expiring soon
            "days_until_expiry": days_until_expiry
        })
    
    return {
        "data": result,
        "count": len(result),
        "message": "Services expiring within 15 days"
    }

@router.get("/payment-due", response_model=dict, status_code=status.HTTP_200_OK)
def get_payment_due_services(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get list of all services with payment due in the next 15 days
    Returns services with color codes (yellow for due soon, red for overdue)
    """
    from datetime import date
    from app.services.service_service import get_overdue_services
    
    services_due_soon = get_services_payment_due(db)
    services_overdue = get_overdue_services(db)
    
    result = []
    
    # Add services due soon (yellow)
    for service in services_due_soon:
        if service not in services_overdue:
            result.append({
                "id": service.id,
                "service_name": service.service_name,
                "vendor_id": service.vendor_id,
                "vendor_name": service.vendor.name,
                "payment_due_date": service.payment_due_date.isoformat(),
                "amount": float(service.amount),
                "status": service.status.value,
                "color_code": "yellow",  # Yellow for due soon
                "days_until_due": (service.payment_due_date - date.today()).days
            })
    
    # Add overdue services (red)
    for service in services_overdue:
        result.append({
            "id": service.id,
            "service_name": service.service_name,
            "vendor_id": service.vendor_id,
            "vendor_name": service.vendor.name,
            "payment_due_date": service.payment_due_date.isoformat(),
            "amount": float(service.amount),
            "status": service.status.value,
            "color_code": "red",  # Red for overdue
            "days_overdue": (date.today() - service.payment_due_date).days
        })
    
    return {
        "data": result,
        "count": len(result),
        "message": "Services with payment due within 15 days or overdue"
    }

@router.put("/{service_id}/status", response_model=ServiceResponse, status_code=status.HTTP_200_OK)
def update_service_status_endpoint(
    service_id: int,
    status_update: ServiceStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update the status of a contract/service
    Valid statuses: Active, Expired, Payment Pending, Completed
    """
    try:
        service = update_service_status(db, service_id, status_update)
        if not service:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Service with ID {service_id} not found"
            )
        return service
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

