from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database.session import Base
from app.models.base import TimestampMixin

class User(Base, TimestampMixin):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    mobile_number = Column(String(20), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    
    role = Column(String(30), nullable=False) # SUPER_ADMIN, COMPANY_CEO, COMPANY_ADMIN, ANALYST, VIEWER
    is_active = Column(Boolean, default=True, nullable=False)
    
    # Optional company linkage. Super Admins and generic Viewers might not belong to one company.
    # Company Admins and Analysts MUST belong to a company.
    company_id = Column(Integer, ForeignKey('companies.id', ondelete='CASCADE'), nullable=True, index=True)
    
    company = relationship("Company", back_populates="users")

    def __repr__(self) -> str:
        return f"<User(email='{self.email}', role='{self.role}')>"
