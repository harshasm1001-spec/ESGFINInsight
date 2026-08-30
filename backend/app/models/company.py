from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.database.session import Base
from app.models.base import TimestampMixin

class Company(Base, TimestampMixin):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    company_code = Column(String(50), unique=True, index=True, nullable=False)
    company_name = Column(String(255), unique=True, index=True, nullable=False)
    
    # Registration details
    cin = Column(String(50), unique=True, nullable=True)
    gst_number = Column(String(50), nullable=True)
    pan = Column(String(50), nullable=True)
    fssai = Column(String(50), nullable=True)
    
    sector = Column(String(100), nullable=True)
    industry = Column(String(100), nullable=True)
    website = Column(String(255), nullable=True)
    email = Column(String(120), nullable=True)
    phone = Column(String(20), nullable=True)
    
    registered_address = Column(String(500), nullable=True)
    corporate_address = Column(String(500), nullable=True)
    state = Column(String(100), nullable=True)
    country = Column(String(100), default="India", nullable=False)
    
    # State tracking
    status = Column(String(30), default="PENDING_APPROVAL", nullable=False) # PENDING_APPROVAL, ACTIVE, SUSPENDED
    
    # Relationships
    users = relationship("User", back_populates="company", cascade="all, delete-orphan")
    documents = relationship("Document", back_populates="company", cascade="all, delete-orphan")
    esg_assessments = relationship("ESGAssessment", back_populates="company", cascade="all, delete-orphan")
    financial_assessments = relationship("FinancialAssessment", back_populates="company", cascade="all, delete-orphan")
    integrated_assessments = relationship("IntegratedAssessment", back_populates="company", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Company(code='{self.company_code}', name='{self.company_name}')>"
