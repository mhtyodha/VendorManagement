"""
Vendor model
"""
from sqlalchemy import Column, Integer, String, Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.database import Base
import enum

class VendorStatus(str, enum.Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"

class Vendor(Base):
    __tablename__ = "vendors"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    contact_person = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, index=True)
    phone = Column(String(50), nullable=True)
    status = Column(SQLEnum(VendorStatus), default=VendorStatus.ACTIVE, nullable=False)
    
    # Relationship with services
    services = relationship("Service", back_populates="vendor", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Vendor(id={self.id}, name='{self.name}', status='{self.status}')>"

