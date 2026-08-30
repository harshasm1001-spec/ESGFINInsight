from abc import ABC, abstractmethod
from typing import List

class LLMProvider(ABC):
    """Abstraction layer for future LLM integration."""
    
    @abstractmethod
    def generate_recommendation(self, score: float, category: str) -> str:
        pass
        
    @abstractmethod
    def summarize_evidence(self, text: str) -> str:
        pass
        
    @abstractmethod
    def explain_score(self, score_data: dict) -> str:
        pass


class DeterministicRecommendationProvider(LLMProvider):
    """Deterministic fallback when no LLM is available."""
    
    def generate_recommendation(self, score: float, category: str) -> str:
        if score >= 80:
            return f"Excellent performance in {category}. Maintain current strategies."
        elif score >= 50:
            return f"Average performance in {category}. Consider implementing standard industry practices to improve."
        else:
            return f"Poor performance in {category}. Immediate action required to address critical gaps."
            
    def summarize_evidence(self, text: str) -> str:
        # Simple extraction of first 200 chars as 'summary'
        if not text:
            return "No evidence provided."
        return text[:200] + ("..." if len(text) > 200 else "")
        
    def explain_score(self, score_data: dict) -> str:
        return f"Score of {score_data.get('score', 0)} calculated based on provided metrics."

class ScoringEngine:
    def __init__(self, ai_provider: LLMProvider = DeterministicRecommendationProvider()):
        self.ai = ai_provider
        
    def calculate_esg_score(self, evidence_data: List[dict]) -> dict:
        total_score = 0
        max_score = 0
        
        for item in evidence_data:
            # Deterministic: if evidence is provided and verified, give full points
            if item.get("is_verified", False):
                total_score += 10
            elif item.get("content"):
                total_score += 5
            max_score += 10
            
        final_score = (total_score / max_score * 100) if max_score > 0 else 0
        
        return {
            "score": round(final_score, 2),
            "recommendation": self.ai.generate_recommendation(final_score, "ESG"),
            "explanation": self.ai.explain_score({"score": final_score, "type": "ESG"})
        }
        
    def calculate_financial_score(self, ratios: List[dict]) -> dict:
        total_score = 0
        max_score = len(ratios) * 100
        
        for ratio in ratios:
            name = ratio.get("name", "")
            value = ratio.get("value", 0.0)
            min_val = ratio.get("min_val", 0.0)
            max_val = ratio.get("max_val", 100.0)
            
            # Avoid division by zero
            if max_val - min_val == 0:
                score = 50.0
            else:
                if name == "Debt-to-Equity Ratio":
                    # Inverse Score: (Max - Company value) / (Max - Min) * 100
                    score = ((max_val - value) / (max_val - min_val)) * 100
                else:
                    # Normal Score: (Company Value - Min value) / (Max - Min) * 100
                    score = ((value - min_val) / (max_val - min_val)) * 100
            
            # Bound score between 0 and 100
            score = max(0, min(100, score))
            total_score += score
                
        final_score = (total_score / max_score * 100) if max_score > 0 else 0
        
        return {
            "score": round(final_score, 2),
            "recommendation": self.ai.generate_recommendation(final_score, "Financials"),
            "explanation": self.ai.explain_score({"score": final_score, "type": "Financials"})
        }

    def calculate_integrated_score(self, esg_score: float, fin_score: float, esg_weight: float = 0.5) -> dict:
        # Integrated Framework = (ESG Readiness Score + Financial Compliance Score) / 2
        integrated = (esg_score + fin_score) / 2
        
        # Performance Category
        if integrated >= 90.0:
            category = "Excellent"
        elif integrated >= 80.0:
            category = "Very Good"
        elif integrated >= 70.0:
            category = "Good"
        elif integrated >= 60.0:
            category = "Satisfactory"
        elif integrated >= 50.0:
            category = "Needs Improvement"
        else:
            category = "Poor"
            
        return {
            "score": round(integrated, 2),
            "performance_category": category,
            "recommendation": self.ai.generate_recommendation(integrated, "Integrated Performance")
        }
