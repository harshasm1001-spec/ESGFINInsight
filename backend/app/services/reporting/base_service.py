from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from app.models.report import Report, ReportAuditLog
from app.models.user import User

class ReportService:
    def __init__(self, db: Session, user: User):
        self.db = db
        self.user = user

    def create_report_record(self, company_id: int, report_type: str, assessment_id: Optional[int] = None) -> Report:
        """Create a new report record with an incremented version."""
        # Find the latest version
        latest_report = self.db.query(Report).filter(
            Report.company_id == company_id,
            Report.report_type == report_type,
            Report.assessment_id == assessment_id
        ).order_by(Report.version.desc()).first()
        
        version = (latest_report.version + 1) if latest_report else 1
        
        new_report = Report(
            company_id=company_id,
            report_type=report_type,
            assessment_id=assessment_id,
            generated_by_id=self.user.id,
            version=version,
            status="GENERATING"
        )
        self.db.add(new_report)
        self.db.commit()
        self.db.refresh(new_report)
        return new_report

    def log_audit_event(self, action: str, entity_type: str, entity_id: int, reason: str = None):
        """Log an immutable audit event."""
        log_entry = ReportAuditLog(
            user_id=self.user.id,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            reason=reason
        )
        self.db.add(log_entry)
        self.db.commit()

    def generate_report_data(self, company_id: int, assessment_id: Optional[int]) -> Dict[str, Any]:
        """Override this method in subclasses to generate specific report data."""
        raise NotImplementedError("Subclasses must implement generate_report_data")
