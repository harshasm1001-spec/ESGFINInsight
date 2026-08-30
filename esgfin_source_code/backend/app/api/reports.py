from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
import json

from app.core.deps import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.models.report import Report
from app.core.security import verify_tenant_access

from app.services.reporting.executive_service import ExecutiveReportService
from app.services.reporting.esg_service import ESGReportService
from app.services.reporting.financial_service import FinancialReportService
from app.services.reporting.integrated_service import IntegratedReportService

router = APIRouter()

class ReportGenerateRequest(BaseModel):
    company_id: int
    report_type: str
    assessment_id: Optional[int] = None

class ReportResponse(BaseModel):
    id: int
    report_type: str
    company_id: int
    assessment_id: Optional[int]
    version: int
    status: str
    
    class Config:
        from_attributes = True

def get_service_for_type(report_type: str, db: Session, user: User):
    if report_type == "EXECUTIVE":
        return ExecutiveReportService(db, user)
    elif report_type == "ESG":
        return ESGReportService(db, user)
    elif report_type == "FINANCIAL":
        return FinancialReportService(db, user)
    elif report_type == "INTEGRATED":
        return IntegratedReportService(db, user)
    else:
        raise HTTPException(status_code=400, detail=f"Unsupported report type: {report_type}")

def generate_report_background_task(report_id: int, company_id: int, report_type: str, assessment_id: Optional[int], user_id: int, db: Session):
    """Background task to generate report data."""
    try:
        user = db.query(User).filter(User.id == user_id).first()
        svc = get_service_for_type(report_type, db, user)
        
        # Generate the data
        data = svc.generate_report_data(company_id, assessment_id)
        
        # Save snapshot
        report = db.query(Report).filter(Report.id == report_id).first()
        if data.get("error"):
            report.status = "FAILED"
            # Optional: log the error
        else:
            report.data_snapshot = data
            report.status = "READY"
            
        svc.log_audit_event("GENERATE_REPORT", "REPORT", report.id, reason=f"Generated {report_type} report version {report.version}")
        
        db.commit()
    except Exception as e:
        db.rollback()
        report = db.query(Report).filter(Report.id == report_id).first()
        if report:
            report.status = "FAILED"
            db.commit()
        print(f"Report generation failed: {str(e)}")

@router.post("/generate", response_model=ReportResponse)
def generate_report(
    req: ReportGenerateRequest, 
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    """Trigger generation of a new report version."""
    if not verify_tenant_access(current_user, req.company_id):
        raise HTTPException(status_code=403, detail="Not authorized to access this company's reports")
        
    svc = get_service_for_type(req.report_type, db, current_user)
    
    # Create the report record
    report = svc.create_report_record(req.company_id, req.report_type, req.assessment_id)
    
    # Queue background task
    background_tasks.add_task(
        generate_report_background_task,
        report.id,
        req.company_id,
        req.report_type,
        req.assessment_id,
        current_user.id,
        db
    )
    
    return report

@router.get("/", response_model=List[ReportResponse])
def get_reports(
    company_id: Optional[int] = None,
    report_type: Optional[str] = None,
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    """Get history of generated reports."""
    query = db.query(Report)
    
    if company_id:
        if not verify_tenant_access(current_user, company_id):
            raise HTTPException(status_code=403, detail="Not authorized")
        query = query.filter(Report.company_id == company_id)
    elif current_user.role not in ["SUPER_ADMIN"]:
        # If no company_id provided and not a super admin, restrict to their own company
        if current_user.company_id:
            query = query.filter(Report.company_id == current_user.company_id)
        else:
            return [] # e.g. a detached analyst or viewer might need specific rules

    if report_type:
        query = query.filter(Report.report_type == report_type)
        
    reports = query.order_by(Report.created_at.desc()).all()
    return reports

@router.get("/{report_id}")
def get_report_details(
    report_id: int,
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    """Get full report data snapshot for preview/download."""
    report = db.query(Report).filter(Report.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
        
    if not verify_tenant_access(current_user, report.company_id):
        raise HTTPException(status_code=403, detail="Not authorized")
        
    # Log the view action
    log_entry = ReportAuditLog(
        user_id=current_user.id,
        action="VIEW_REPORT",
        entity_type="REPORT",
        entity_id=report.id
    )
    db.add(log_entry)
    db.commit()
    
    return {
        "id": report.id,
        "report_type": report.report_type,
        "company_id": report.company_id,
        "version": report.version,
        "status": report.status,
        "created_at": report.created_at,
        "data": report.data_snapshot
    }
