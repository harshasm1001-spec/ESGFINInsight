from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class AssessmentResponse(BaseModel):
    id: int
    company_id: int
    financial_year: str
    total_score: float
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class ESGEvidenceCreate(BaseModel):
    indicator_id: int
    document_id: Optional[int]
    content: str
    is_verified: bool = False

class ESGAssessmentResponse(AssessmentResponse):
    environmental_score: float
    social_score: float
    governance_score: float

class FinancialRatioCreate(BaseModel):
    ratio_id: int
    value: float

class FinancialAssessmentResponse(AssessmentResponse):
    liquidity_score: float
    solvency_score: float
    profitability_score: float

class IntegratedAssessmentResponse(AssessmentResponse):
    esg_score_id: int
    financial_score_id: int
    recommendation_summary: Optional[str]
