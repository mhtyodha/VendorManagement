"""
Service/Contract model
"""
from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from app.database import Base
import enum
from datetime import date

class ServiceStatus(str, enum.Enum):
    ACTIVE = "Active"
    EXPIRED = "Expired"
    PAYMENT_PENDING = "Payment Pending"
    COMPLETED = "Completed"

class Service(Base):
    __tablename__ = "services"
    
    id = Column(Integer, primary_key=True, index=True)
    service_name = Column(String(255), nullable=False, index=True)
    start_date = Column(Date, nullable=False)
    expiry_date = Column(Date, nullable=False, index=True)
    payment_due_date = Column(Date, nullable=False, index=True)
    amount = Column(Numeric(10, 2), nullable=False)
    status = Column(SQLEnum(ServiceStatus), default=ServiceStatus.ACTIVE, nullable=False)
    
    # Foreign key to vendor
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    
    # Relationship with vendor
    vendor = relationship("Vendor", back_populates="services")
    
    def __repr__(self):
        return f"<Service(id={self.id}, service_name='{self.service_name}', status='{self.status}')>"
    
    def is_expiring_soon(self, days: int = 15) -> bool:
        """Check if service is expiring within specified days"""
        from datetime import date, timedelta
        today = date.today()
        expiry_threshold = today + timedelta(days=days)
        return self.expiry_date <= expiry_threshold and self.expiry_date >= today
    
    def is_payment_due_soon(self, days: int = 15) -> bool:
        """Check if payment is due within specified days"""
        from datetime import date, timedelta
        today = date.today()
        due_threshold = today + timedelta(days=days)
        return self.payment_due_date <= due_threshold and self.payment_due_date >= today
    
    def is_overdue(self) -> bool:
        """Check if payment is overdue"""
        from datetime import date
        return self.payment_due_date < date.today()

