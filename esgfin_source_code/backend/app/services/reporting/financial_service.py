from typing import Dict, Any, Optional
from .base_service import ReportService
from app.models.assessment import FinancialAssessment, FinancialRatioScore

class FinancialReportService(ReportService):
    def generate_report_data(self, company_id: int, assessment_id: Optional[int]) -> Dict[str, Any]:
        """Generate detailed Financial Compliance report."""
        
        query = self.db.query(FinancialAssessment).filter(FinancialAssessment.company_id == company_id)
        if assessment_id:
            # Note: The provided assessment_id might be an integrated_assessment.id depending on context,
            # but usually we pass the specific assessment ID or rely on the latest one.
            query = query.filter(FinancialAssessment.id == assessment_id)
            
        financial = query.order_by(FinancialAssessment.created_at.desc()).first()
        
        if not financial:
            return {"error": "No financial assessment found."}
            
        ratios = self.db.query(FinancialRatioScore).filter(FinancialRatioScore.assessment_id == financial.id).all()
        
        ratios_data = []
        for r in ratios:
            ratios_data.append({
                "ratio_code": r.ratio_code,
                "raw_value": r.calculated_value,
                "normalized_score": r.normalized_score,
                "interpretation": "Good" if r.normalized_score and r.normalized_score > 70 else "Needs Improvement"
            })
            
        data = {
            "metadata": {
                "company_id": company_id,
                "assessment_id": financial.id,
                "financial_year": financial.financial_year
            },
            "overall_score": financial.financial_compliance_score,
            "ratios": ratios_data,
            "analyst_remarks": financial.analyst_remarks
        }
        
        return data
