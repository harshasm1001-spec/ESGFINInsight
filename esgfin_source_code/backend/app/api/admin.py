from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_active_superuser, get_current_user
from app.models.company import Company
from app.schemas.company import CompanyResponse

router = APIRouter(prefix="/admin/companies", tags=["admin"])

@router.get("", response_model=list[CompanyResponse])
def list_companies(db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role in ["SUPER_ADMIN", "VIEWER"]:
        return db.query(Company).all()
    elif user.company_id:
        return db.query(Company).filter(Company.id == user.company_id).all()
    return []

@router.post("/{company_id}/approve", response_model=CompanyResponse)
def approve_company(company_id: int, db: Session = Depends(get_db), superuser=Depends(get_current_active_superuser)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    if company.status == "ACTIVE":
        raise HTTPException(status_code=400, detail="Company is already active")
        
    company.status = "ACTIVE"
    db.commit()
    db.refresh(company)
    return company

@router.post("/{company_id}/reject", response_model=CompanyResponse)
def reject_company(company_id: int, db: Session = Depends(get_db), superuser=Depends(get_current_active_superuser)):
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
        
    company.status = "REJECTED"
    db.commit()
    db.refresh(company)
    return company

@router.get("/analytics/ratios")
def get_company_ratios(db: Session = Depends(get_db), user=Depends(get_current_user)):
    from app.models.assessment import FinancialAssessment, FinancialRatioScore
    # Fetch active companies
    companies = db.query(Company).filter(Company.status == "ACTIVE").all()
    results = []

    for company in companies:
        # Get the latest completed financial assessment
        assessment = db.query(FinancialAssessment).filter(
            FinancialAssessment.company_id == company.id,
            FinancialAssessment.status == "COMPLETED"
        ).order_by(FinancialAssessment.created_at.desc()).first()
        
        if assessment:
            ratios = db.query(FinancialRatioScore).filter(
                FinancialRatioScore.assessment_id == assessment.id
            ).all()
            
            ratio_dict = {r.ratio_code: r.normalized_score for r in ratios}
            
            results.append({
                "name": company.company_name,
                "currentRatio": ratio_dict.get("Current Ratio", 0),
                "cashRatio": ratio_dict.get("Cash Ratio", 0),
                "netProfitMargin": ratio_dict.get("Net Profit Margin", 0),
                "roa": ratio_dict.get("Return on Assets (ROA)", 0),
                "assetTurnover": ratio_dict.get("Asset Turnover Ratio", 0),
                "debtToEquity": ratio_dict.get("Debt-to-Equity Ratio", 0),
                "finalScore": assessment.financial_compliance_score
            })
            
    return results
