from typing import Dict, Any, Optional
from .base_service import ReportService
from app.models.assessment import ESGAssessment, ESGEvidence
from app.models.config import ESGIndicator

class ESGReportService(ReportService):
    def generate_report_data(self, company_id: int, assessment_id: Optional[int]) -> Dict[str, Any]:
        """Generate detailed ESG Readiness report including evidence mapping."""
        
        query = self.db.query(ESGAssessment).filter(ESGAssessment.company_id == company_id)
        if assessment_id:
            query = query.filter(ESGAssessment.id == assessment_id)
            
        esg = query.order_by(ESGAssessment.created_at.desc()).first()
        
        if not esg:
            return {"error": "No ESG assessment found."}
            
        # Fetch evidence mappings
        evidence_list = self.db.query(ESGEvidence).filter(ESGEvidence.assessment_id == esg.id).all()
        
        evidence_data = []
        for ev in evidence_list:
            # We would typically join with ESGIndicator to get the full indicator name/category
            indicator = self.db.query(ESGIndicator).filter(ESGIndicator.indicator_code == ev.indicator_code).first()
            
            evidence_data.append({
                "indicator_code": ev.indicator_code,
                "category": indicator.category if indicator else "Unknown",
                "score": ev.score,
                "evidence_text": ev.evidence_text,
                "page_number": ev.page_number,
                "verified": ev.verified_by_analyst
            })
            
        data = {
            "metadata": {
                "company_id": company_id,
                "assessment_id": esg.id,
                "financial_year": esg.financial_year
            },
            "scores": {
                "overall": esg.esg_readiness_score,
                "environmental": esg.environmental_score,
                "social": esg.social_score,
                "governance": esg.governance_score
            },
            "evidence": evidence_data,
            "analyst_remarks": esg.analyst_remarks
        }
        
        return data
