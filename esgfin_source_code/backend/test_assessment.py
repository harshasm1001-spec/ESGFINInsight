import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.deps import SessionLocal
from app.api.assessment import trigger_financial_assessment
from app.models.user import User
from app.models.company import Company
from app.models.assessment import FinancialRatioScore

db = SessionLocal()
analyst = db.query(User).filter(User.role == 'ANALYST').first() or db.query(User).first()
company = db.query(Company).filter(Company.company_name == 'Chatan Foods').first()

try:
    res = trigger_financial_assessment(company_id=company.id, financial_year="2023-2024", db=db, current_user=analyst)
    print("Success:", res)
    
    ratios = db.query(FinancialRatioScore).filter(FinancialRatioScore.assessment_id == res["id"]).all()
    for r in ratios:
        print(r.ratio_code, r.normalized_score)
except Exception as e:
    import traceback
    traceback.print_exc()
