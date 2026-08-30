from sqlalchemy import Column, Integer, String, Text, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.database.session import Base
from app.models.base import TimestampMixin, TenantMixin

class Report(Base, TimestampMixin, TenantMixin):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    report_type = Column(String(100), nullable=False, index=True) # EXECUTIVE, ESG, FINANCIAL, INTEGRATED, ANALYST, GAP, RECOMMENDATION
    
    # Relationships to existing entities
    assessment_id = Column(Integer, ForeignKey('integrated_assessments.id', ondelete='SET NULL'), nullable=True)
    generated_by_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    
    version = Column(Integer, default=1, nullable=False)
    status = Column(String(50), default="GENERATING") # GENERATING, READY, FAILED, ARCHIVED
    
    # Store snapshot of data to guarantee immutability of historical reports
    data_snapshot = Column(JSON, nullable=True) 
    
    file_path_pdf = Column(String(500), nullable=True)
    file_path_excel = Column(String(500), nullable=True)
    
    company = relationship("Company")
    generated_by = relationship("User")
    assessment = relationship("IntegratedAssessment")


class ReportAuditLog(Base, TimestampMixin):
    __tablename__ = "report_audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='SET NULL'), nullable=True)
    
    action = Column(String(100), nullable=False) # e.g., GENERATE_REPORT, DOWNLOAD_REPORT, VIEW_REPORT
    entity_type = Column(String(100), nullable=False) # e.g., REPORT, COMPANY, USER
    entity_id = Column(Integer, nullable=True)
    
    previous_value = Column(String(500), nullable=True)
    new_value = Column(String(500), nullable=True)
    reason = Column(String(500), nullable=True)
    
    ip_address = Column(String(100), nullable=True)
    
    user = relationship("User")
