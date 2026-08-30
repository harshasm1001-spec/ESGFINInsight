from typing import Dict, Any, Optional
from .base_service import ReportService
from .esg_service import ESGReportService
from .financial_service import FinancialReportService
from app.models.assessment import IntegratedAssessment

class IntegratedReportService(ReportService):
    def generate_report_data(self, company_id: int, assessment_id: Optional[int]) -> Dict[str, Any]:
        """Generate the comprehensive Integrated ESGFIN report."""
        
        query = self.db.query(IntegratedAssessment).filter(IntegratedAssessment.company_id == company_id)
        if assessment_id:
            query = query.filter(IntegratedAssessment.id == assessment_id)
            
        integrated = query.order_by(IntegratedAssessment.created_at.desc()).first()
        
        if not integrated:
            return {"error": "No integrated assessment found."}
            
        esg_svc = ESGReportService(self.db, self.user)
        fin_svc = FinancialReportService(self.db, self.user)
        
        esg_data = esg_svc.generate_report_data(company_id, integrated.esg_assessment_id)
        fin_data = fin_svc.generate_report_data(company_id, integrated.financial_assessment_id)
        
        data = {
            "metadata": {
                "company_id": company_id,
                "assessment_id": integrated.id,
                "financial_year": integrated.financial_year
            },
            "integrated_score": integrated.integrated_score,
            "performance_category": integrated.performance_category,
            "esg_details": esg_data,
            "financial_details": fin_data,
            "management_conclusion": "Based on the comprehensive assessment of ESG Readiness and Financial Compliance, the company demonstrates strong operational resilience..."
        }
        
        return data
