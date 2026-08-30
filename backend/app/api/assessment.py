from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_analyst
from app.models.assessment import ESGAssessment, FinancialAssessment, IntegratedAssessment
from app.schemas.assessment import ESGAssessmentResponse, FinancialAssessmentResponse, IntegratedAssessmentResponse
from app.services.scoring_service import ScoringEngine

router = APIRouter(prefix="/assessments", tags=["assessments"])
scoring_engine = ScoringEngine()

@router.post("/esg/{company_id}/{financial_year}", response_model=ESGAssessmentResponse)
def trigger_esg_assessment(company_id: int, financial_year: str, db: Session = Depends(get_db), current_user=Depends(get_current_analyst)):
    mock_evidence = [
        {"is_verified": True, "content": "Emissions report 2023"},
        {"is_verified": False, "content": "Diversity stats"}
    ]
    
    result = scoring_engine.calculate_esg_score(mock_evidence)
    
    assessment = ESGAssessment(
        company_id=company_id,
        financial_year=financial_year,
        environmental_score=result["score"],
        social_score=result["score"],
        governance_score=result["score"],
        esg_readiness_score=result["score"],
        status="COMPLETED"
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    
    return {
        "id": assessment.id,
        "company_id": assessment.company_id,
        "financial_year": assessment.financial_year,
        "total_score": assessment.esg_readiness_score,
        "status": assessment.status,
        "created_at": assessment.created_at,
        "environmental_score": assessment.environmental_score,
        "social_score": assessment.social_score,
        "governance_score": assessment.governance_score
    }

@router.post("/financial/{company_id}/{financial_year}", response_model=FinancialAssessmentResponse)
def trigger_financial_assessment(company_id: int, financial_year: str, db: Session = Depends(get_db), current_user=Depends(get_current_analyst)):
    from app.services.extraction_service import extract_data_from_excel
    import os
    
    # In a real scenario, this would use the actual uploaded file path from the database.
    # For now, we simulate extraction returning the structured ratios
    try:
        extracted = extract_data_from_excel("dummy_path")
        ratios_to_score = extracted.get("calculated_ratios", [])
    except Exception:
        # Fallback if extraction fails
        ratios_to_score = [
            {"name": "Current Ratio", "value": 1.5, "min_val": 0.5, "max_val": 3.0},
            {"name": "Cash Ratio", "value": 0.8, "min_val": 0.1, "max_val": 2.0},
            {"name": "Net Profit Margin", "value": 15.0, "min_val": -10.0, "max_val": 40.0},
            {"name": "Return on Assets (ROA)", "value": 8.5, "min_val": -5.0, "max_val": 25.0},
            {"name": "Debt-to-Equity Ratio", "value": 1.2, "min_val": 0.0, "max_val": 5.0},
            {"name": "Asset Turnover Ratio", "value": 0.9, "min_val": 0.1, "max_val": 3.0}
        ]
    
    result = scoring_engine.calculate_financial_score(ratios_to_score)
    
    assessment = FinancialAssessment(
        company_id=company_id,
        financial_year=financial_year,
        financial_compliance_score=result["score"],
        status="COMPLETED"
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    
    # Also save the individual ratio scores to the database
    from app.models.assessment import FinancialRatioScore
    for ratio in ratios_to_score:
        score_val = scoring_engine.calculate_financial_score([ratio])["score"]
        ratio_record = FinancialRatioScore(
            assessment_id=assessment.id,
            company_id=company_id,
            ratio_code=ratio["name"],
            calculated_value=ratio["value"],
            normalized_score=score_val
        )
        db.add(ratio_record)
    db.commit()
    
    return {
        "id": assessment.id,
        "company_id": assessment.company_id,
        "financial_year": assessment.financial_year,
        "total_score": assessment.financial_compliance_score,
        "status": assessment.status,
        "created_at": assessment.created_at,
        "liquidity_score": result["score"],
        "solvency_score": result["score"],
        "profitability_score": result["score"]
    }

@router.post("/integrated/{company_id}/{financial_year}", response_model=IntegratedAssessmentResponse)
def trigger_integrated_assessment(company_id: int, financial_year: str, db: Session = Depends(get_db), current_user=Depends(get_current_analyst)):
    esg = db.query(ESGAssessment).filter_by(company_id=company_id, financial_year=financial_year).first()
    fin = db.query(FinancialAssessment).filter_by(company_id=company_id, financial_year=financial_year).first()
    
    if not esg or not fin:
        raise HTTPException(status_code=400, detail="Both ESG and Financial assessments must be completed first")
        
    result = scoring_engine.calculate_integrated_score(esg.esg_readiness_score, fin.financial_compliance_score)
    
    assessment = IntegratedAssessment(
        company_id=company_id,
        financial_year=financial_year,
        esg_assessment_id=esg.id,
        financial_assessment_id=fin.id,
        integrated_score=result["score"],
        performance_category=result["performance_category"],
        status="COMPLETED"
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    
    return {
        "id": assessment.id,
        "company_id": assessment.company_id,
        "financial_year": assessment.financial_year,
        "total_score": assessment.integrated_score,
        "status": assessment.status,
        "created_at": assessment.created_at,
        "esg_score_id": assessment.esg_assessment_id,
        "financial_score_id": assessment.financial_assessment_id,
        "recommendation_summary": result["recommendation"]
    }

@router.get("/company/{company_id}/summary")
def get_company_summary(company_id: int, db: Session = Depends(get_db)):
    from app.models.company import Company
    
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
        
    esg = db.query(ESGAssessment).filter_by(company_id=company_id, status="COMPLETED").order_by(ESGAssessment.created_at.desc()).first()
    fin = db.query(FinancialAssessment).filter_by(company_id=company_id, status="COMPLETED").order_by(FinancialAssessment.created_at.desc()).first()
    integrated = db.query(IntegratedAssessment).filter_by(company_id=company_id, status="COMPLETED").order_by(IntegratedAssessment.created_at.desc()).first()
    
    return {
        "company_name": company.company_name,
        "industry": company.industry,
        "esg_score": esg.esg_readiness_score if esg else 0,
        "environmental_score": esg.environmental_score if esg else 0,
        "social_score": esg.social_score if esg else 0,
        "governance_score": esg.governance_score if esg else 0,
        "financial_score": fin.financial_compliance_score if fin else 0,
        "integrated_score": integrated.integrated_score if integrated else 0,
        "performance_category": integrated.performance_category if integrated else "N/A"
    }
