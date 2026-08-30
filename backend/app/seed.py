import sys
from app.database.session import SessionLocal
from app.models.company import Company
from app.models.assessment import ESGAssessment, FinancialAssessment, IntegratedAssessment
from app.models.user import User
from app.core.security import get_password_hash

def seed_data():
    db = SessionLocal()
    try:
        # Create Super Admin
        super_admin = db.query(User).filter_by(email="admin@esgfin.com").first()
        if not super_admin:
            super_admin = User(
                email="admin@esgfin.com",
                username="admin",
                full_name="Super Admin",
                hashed_password=get_password_hash("123456789"),
                role="SUPER_ADMIN",
                is_active=True
            )
            db.add(super_admin)
            db.commit()
            
        # Create Britannia
        brit = db.query(Company).filter_by(company_code="BRIT001").first()
        if not brit:
            brit = Company(
                company_code="BRIT001",
                company_name="Britannia Industries",
                sector="FMCG",
                status="ACTIVE",
                country="India"
            )
            db.add(brit)
            db.commit()
            db.refresh(brit)
            
            # Admin User
            brit_admin = User(
                email="admin@britannia.com",
                full_name="Britannia Admin",
                hashed_password=get_password_hash("Admin123!"),
                role="COMPANY_ADMIN",
                company_id=brit.id,
                is_active=True
            )
            db.add(brit_admin)
            
            # Assessments
            esg1 = ESGAssessment(company_id=brit.id, financial_year="2023-24", environmental_score=85.0, social_score=78.5, governance_score=92.0, esg_readiness_score=85.1, status="COMPLETED")
            fin1 = FinancialAssessment(company_id=brit.id, financial_year="2023-24", financial_compliance_score=90.0, status="COMPLETED", analyst_remarks="Strong liquidity and solvency.")
            db.add_all([esg1, fin1])
            db.commit()
            
            int1 = IntegratedAssessment(company_id=brit.id, financial_year="2023-24", esg_assessment_id=esg1.id, financial_assessment_id=fin1.id, integrated_score=87.55, performance_category="Excellent", status="COMPLETED")
            db.add(int1)
            
        # Create Patanjali
        pat = db.query(Company).filter_by(company_code="PAT002").first()
        if not pat:
            pat = Company(
                company_code="PAT002",
                company_name="Patanjali Foods",
                sector="FMCG",
                status="ACTIVE",
                country="India"
            )
            db.add(pat)
            db.commit()
            db.refresh(pat)
            
            pat_admin = User(
                email="admin@patanjali.com",
                full_name="Patanjali Admin",
                hashed_password=get_password_hash("Admin123!"),
                role="COMPANY_ADMIN",
                company_id=pat.id,
                is_active=True
            )
            db.add(pat_admin)
            
            # Assessments
            esg2 = ESGAssessment(company_id=pat.id, financial_year="2023-24", environmental_score=60.0, social_score=65.0, governance_score=55.0, esg_readiness_score=60.0, status="COMPLETED")
            fin2 = FinancialAssessment(company_id=pat.id, financial_year="2023-24", financial_compliance_score=75.0, status="COMPLETED", analyst_remarks="Average profitability.")
            db.add_all([esg2, fin2])
            db.commit()
            
            int2 = IntegratedAssessment(company_id=pat.id, financial_year="2023-24", esg_assessment_id=esg2.id, financial_assessment_id=fin2.id, integrated_score=67.5, performance_category="Average", status="COMPLETED")
            db.add(int2)
            
        db.commit()
        print("Test data seeded successfully!")
    except Exception as e:
        print(f"Failed to seed data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
