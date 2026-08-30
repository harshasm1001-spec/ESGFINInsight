import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.deps import SessionLocal
from app.models.company import Company
from app.models.assessment import FinancialAssessment, FinancialRatioScore

db = SessionLocal()

# Get the latest completed financial assessment for each company
companies = db.query(Company).filter(Company.status == 'ACTIVE').all()
results = []

for company in companies:
    # Get latest assessment
    assessment = db.query(FinancialAssessment).filter(
        FinancialAssessment.company_id == company.id,
        FinancialAssessment.status == 'COMPLETED'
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

print(results)
