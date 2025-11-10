"""
Vendor routes
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.user import User
from app.utils.auth import get_current_user
from app.schemas.vendor import VendorCreate, VendorUpdate, VendorResponse
from app.services.vendor_service import (
    get_vendors,
    get_vendor,
    create_vendor,
    update_vendor,
    delete_vendor
)
from app.models.service import Service

router = APIRouter()

@router.get("", response_model=dict, status_code=status.HTTP_200_OK)
def list_vendors(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Search by name, email, or contact person"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get paginated list of all vendors with their active services
    """
    skip = (page - 1) * page_size
    vendors, total = get_vendors(db, skip=skip, limit=page_size, search=search)
    
    # Load services for each vendor
    for vendor in vendors:
        vendor.services = [s for s in vendor.services if s.status.value == "Active"]
    
    return {
        "data": vendors,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total": total,
            "pages": (total + page_size - 1) // page_size
        }
    }

@router.get("/{vendor_id}", response_model=VendorResponse, status_code=status.HTTP_200_OK)
def get_vendor_by_id(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get vendor by ID"""
    vendor = get_vendor(db, vendor_id)
    if not vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vendor with ID {vendor_id} not found"
        )
    return vendor

@router.post("", response_model=VendorResponse, status_code=status.HTTP_201_CREATED)
def create_new_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new vendor
    
    Example request:
    ```json
    {
        "name": "ABC Corporation",
        "contact_person": "John Doe",
        "email": "john@abccorp.com",
        "phone": "+1-234-567-8900",
        "status": "Active"
    }
    ```
    """
    try:
        db_vendor = create_vendor(db, vendor)
        return db_vendor
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.put("/{vendor_id}", response_model=VendorResponse, status_code=status.HTTP_200_OK)
def update_vendor_details(
    vendor_id: int,
    vendor_update: VendorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update existing vendor details"""
    db_vendor = update_vendor(db, vendor_id, vendor_update)
    if not db_vendor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vendor with ID {vendor_id} not found"
        )
    return db_vendor

@router.delete("/{vendor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vendor_by_id(
    vendor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a vendor"""
    success = delete_vendor(db, vendor_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vendor with ID {vendor_id} not found"
        )
    return None

