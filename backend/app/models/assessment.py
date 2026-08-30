from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from app.database.session import Base
from app.models.base import TimestampMixin, TenantMixin

class ESGAssessment(Base, TimestampMixin, TenantMixin):
    __tablename__ = "esg_assessments"

    id = Column(Integer, primary_key=True, index=True)
    financial_year = Column(String(20), nullable=False)
    
    status = Column(String(30), default="DRAFT") # DRAFT, PENDING_REVIEW, VERIFIED, REJECTED
    
    environmental_score = Column(Float, nullable=True)
    social_score = Column(Float, nullable=True)
    governance_score = Column(Float, nullable=True)
    esg_readiness_score = Column(Float, nullable=True)
    
    analyst_remarks = Column(Text, nullable=True)
    
    company = relationship("Company", back_populates="esg_assessments")
    evidence = relationship("ESGEvidence", back_populates="assessment", cascade="all, delete-orphan")


class ESGEvidence(Base, TimestampMixin, TenantMixin):
    __tablename__ = "esg_evidence"

    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey('esg_assessments.id', ondelete='CASCADE'), nullable=False)
    
    indicator_code = Column(String(20), nullable=False) # e.g. E1, E2, S1
    score = Column(Integer, nullable=False) # 0 or 1
    evidence_text = Column(Text, nullable=True)
    
    source_document_id = Column(Integer, ForeignKey('documents.id', ondelete='SET NULL'), nullable=True)
    page_number = Column(String(50), nullable=True)
    
    verified_by_analyst = Column(Boolean, default=False)
    
    assessment = relationship("ESGAssessment", back_populates="evidence")
    company = relationship("Company")


class FinancialAssessment(Base, TimestampMixin, TenantMixin):
    __tablename__ = "financial_assessments"

    id = Column(Integer, primary_key=True, index=True)
    financial_year = Column(String(20), nullable=False)
    
    status = Column(String(30), default="DRAFT") # DRAFT, PENDING_REVIEW, VERIFIED, REJECTED
    
    financial_compliance_score = Column(Float, nullable=True)
    
    analyst_remarks = Column(Text, nullable=True)
    
    company = relationship("Company", back_populates="financial_assessments")
    ratios = relationship("FinancialRatioScore", back_populates="assessment", cascade="all, delete-orphan")


class FinancialRatioScore(Base, TimestampMixin, TenantMixin):
    __tablename__ = "financial_ratio_scores"

    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey('financial_assessments.id', ondelete='CASCADE'), nullable=False)
    
    ratio_code = Column(String(50), nullable=False) # e.g., CURRENT_RATIO, ROA
    calculated_value = Column(Float, nullable=False)
    normalized_score = Column(Float, nullable=True) # 0 to 100 based on benchmark
    
    source_document_id = Column(Integer, ForeignKey('documents.id', ondelete='SET NULL'), nullable=True)
    
    assessment = relationship("FinancialAssessment", back_populates="ratios")
    company = relationship("Company")


class IntegratedAssessment(Base, TimestampMixin, TenantMixin):
    __tablename__ = "integrated_assessments"

    id = Column(Integer, primary_key=True, index=True)
    financial_year = Column(String(20), nullable=False)
    
    status = Column(String(30), default="DRAFT") # DRAFT, APPROVED, PUBLISHED
    
    esg_assessment_id = Column(Integer, ForeignKey('esg_assessments.id', ondelete='CASCADE'), nullable=True)
    financial_assessment_id = Column(Integer, ForeignKey('financial_assessments.id', ondelete='CASCADE'), nullable=True)
    
    integrated_score = Column(Float, nullable=True)
    performance_category = Column(String(50), nullable=True) # Excellent, Very Good, etc.
    
    company = relationship("Company", back_populates="integrated_assessments")
