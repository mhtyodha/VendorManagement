"""
Pydantic schemas for Vendor
"""
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import date
from app.schemas.service import ServiceResponse

class VendorBase(BaseModel):
    name: str
    contact_person: str
    email: EmailStr
    phone: Optional[str] = None
    status: str = "Active"

class VendorCreate(VendorBase):
    pass

class VendorUpdate(BaseModel):
    name: Optional[str] = None
    contact_person: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    status: Optional[str] = None

class VendorResponse(VendorBase):
    id: int
    services: List[ServiceResponse] = []
    
    class Config:
        from_attributes = True

