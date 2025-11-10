"""
Business logic for vendor operations
"""
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from app.models.vendor import Vendor, VendorStatus
from app.models.service import Service
from app.schemas.vendor import VendorCreate, VendorUpdate

def get_vendors(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = None
) -> tuple[List[Vendor], int]:
    """Get paginated list of vendors with optional search"""
    query = db.query(Vendor)
    
    if search:
        query = query.filter(
            or_(
                Vendor.name.ilike(f"%{search}%"),
                Vendor.email.ilike(f"%{search}%"),
                Vendor.contact_person.ilike(f"%{search}%")
            )
        )
    
    total = query.count()
    vendors = query.offset(skip).limit(limit).all()
    
    return vendors, total

def get_vendor(db: Session, vendor_id: int) -> Optional[Vendor]:
    """Get vendor by ID"""
    return db.query(Vendor).filter(Vendor.id == vendor_id).first()

def create_vendor(db: Session, vendor: VendorCreate) -> Vendor:
    """Create a new vendor"""
    db_vendor = Vendor(
        name=vendor.name,
        contact_person=vendor.contact_person,
        email=vendor.email,
        phone=vendor.phone,
        status=VendorStatus(vendor.status)
    )
    db.add(db_vendor)
    db.commit()
    db.refresh(db_vendor)
    return db_vendor

def update_vendor(db: Session, vendor_id: int, vendor_update: VendorUpdate) -> Optional[Vendor]:
    """Update vendor details"""
    db_vendor = get_vendor(db, vendor_id)
    if not db_vendor:
        return None
    
    update_data = vendor_update.dict(exclude_unset=True)
    if "status" in update_data:
        update_data["status"] = VendorStatus(update_data["status"])
    
    for field, value in update_data.items():
        setattr(db_vendor, field, value)
    
    db.commit()
    db.refresh(db_vendor)
    return db_vendor

def delete_vendor(db: Session, vendor_id: int) -> bool:
    """Delete a vendor"""
    db_vendor = get_vendor(db, vendor_id)
    if not db_vendor:
        return False
    
    db.delete(db_vendor)
    db.commit()
    return True

