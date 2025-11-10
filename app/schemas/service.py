"""
Pydantic schemas for Service/Contract
"""
from pydantic import BaseModel
from typing import Optional
from datetime import date
from decimal import Decimal

class ServiceBase(BaseModel):
    service_name: str
    start_date: date
    expiry_date: date
    payment_due_date: date
    amount: Decimal
    status: str = "Active"

class ServiceCreate(ServiceBase):
    vendor_id: int

class ServiceUpdate(BaseModel):
    service_name: Optional[str] = None
    start_date: Optional[date] = None
    expiry_date: Optional[date] = None
    payment_due_date: Optional[date] = None
    amount: Optional[Decimal] = None
    status: Optional[str] = None

class ServiceStatusUpdate(BaseModel):
    status: str

class ServiceResponse(ServiceBase):
    id: int
    vendor_id: int
    
    class Config:
        from_attributes = True

