import re
from typing import Dict, List, Tuple
from sqlalchemy.orm import Session
from app.models.document import Document
from app.models.assessment import ESGAssessment, ESGEvidence
import fitz  # PyMuPDF

# Define the keywords for each variable based on the ESG Framework
ESG_VARIABLES = {
    "E1": {
        "name": "Climate Risk & Climate Strategy",
        "keywords": ["climate risk", "climate strategy", "mitigate climate-related risk", "greenhouse gas", "ghg emissions", "climate change policy", "carbon footprint", "net zero"]
    },
    "E2": {
        "name": "Energy Management & Renewable Energy Programme",
        "keywords": ["energy management", "renewable energy", "energy efficiency", "energy conservation", "solar power", "wind energy", "energy consumption reduction"]
    },
    "E3": {
        "name": "Water Conservation & Recycling System",
        "keywords": ["water conservation", "recycling system", "rainwater harvesting", "wastewater treatment", "water recycling", "zero liquid discharge", "water efficiency"]
    },
    "E4": {
        "name": "Waste Reduction & Circular Economy Programme",
        "keywords": ["waste reduction", "circular economy", "waste minimization", "resource recovery", "responsible waste disposal", "zero waste to landfill", "e-waste management"]
    },
    "E5": {
        "name": "Environmental Management System (EMS) / Environmental Compliance Framework",
        "keywords": ["environmental management system", "ems", "environmental compliance", "iso 14001", "environmental policy", "environmental regulations"]
    },
    "S1": {
        "name": "Employee Welfare Programme",
        "keywords": ["employee welfare", "work-life balance", "employee engagement", "workforce well-being", "employee benefits", "maternity leave", "paternity leave", "employee well-being"]
    },
    "S2": {
        "name": "Occupational Health & Safety Management System",
        "keywords": ["occupational health", "safety management system", "accident prevention", "iso 45001", "employee health", "workplace safety", "zero harm", "lost time injury"]
    },
    "S3": {
        "name": "Employee Learning & Development Programme",
        "keywords": ["employee learning", "development programme", "employee training", "skill development", "continuous learning", "career advancement", "training hours", "upskilling"]
    },
    "S4": {
        "name": "Diversity & Equal Opportunity Policy",
        "keywords": ["diversity", "equal opportunity", "inclusion", "gender equality", "non-discrimination", "women in workforce", "differently abled", "posh policy"]
    },
    "S5": {
        "name": "Community Engagement & CSR Programme",
        "keywords": ["community engagement", "csr programme", "corporate social responsibility", "social investment", "community development", "philanthropy", "csr initiatives"]
    },
    "G1": {
        "name": "Board-approved ESG & Sustainability Policies",
        "keywords": ["board-approved esg", "sustainability policies", "board of directors approval", "responsible business policies", "esg committee", "board level esg"]
    },
    "G2": {
        "name": "Independent Board Oversight",
        "keywords": ["independent board", "board oversight", "board independence", "governance committees", "independent directors", "audit committee", "nomination and remuneration"]
    },
    "G3": {
        "name": "Anti-corruption & Code of Conduct",
        "keywords": ["anti-corruption", "code of conduct", "ethical business practices", "whistleblower mechanism", "vigil mechanism", "anti-bribery", "ethics policy"]
    },
    "G4": {
        "name": "Enterprise Risk Management Framework",
        "keywords": ["enterprise risk management", "risk management framework", "mitigating strategic risk", "operational risk", "risk assessment", "risk mitigation", "erm framework"]
    },
    "G5": {
        "name": "Stakeholder Engagement Mechanism",
        "keywords": ["stakeholder engagement", "stakeholder concerns", "communicating with stakeholders", "materiality assessment", "stakeholder consultation", "grievance redressal"]
    },
    "G6": {
        "name": "Information Security & Data Privacy Governance",
        "keywords": ["information security", "data privacy", "cybersecurity", "digital risk management", "iso 27001", "data protection policy", "privacy policy"]
    },
    "G7": {
        "name": "Regulatory & Legal Compliance Framework",
        "keywords": ["regulatory compliance", "legal compliance framework", "statutory requirements", "corporate governance standards", "compliance management system", "non-compliance"]
    }
}

class BRSRProcessor:
    def __init__(self, db: Session):
        self.db = db

    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extracts text from a PDF file using PyMuPDF."""
        try:
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                text += page.get_text("text") + "\n"
            return text
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return ""

    def analyze_text_for_variables(self, text: str) -> Dict[str, Tuple[int, str]]:
        """
        Analyzes the extracted text against the ESG keywords.
        Returns a dictionary mapping variable code to (score, evidence_text).
        """
        # Split text into sentences/paragraphs for better context extraction
        # A simple split by common punctuation and newlines
        paragraphs = [p.strip() for p in re.split(r'\n\s*\n|\.\s', text) if len(p.strip()) > 20]
        
        results = {}
        text_lower = text.lower()
        
        for code, details in ESG_VARIABLES.items():
            found = False
            evidence = ""
            
            for keyword in details["keywords"]:
                if keyword.lower() in text_lower:
                    found = True
                    # Find a paragraph containing this keyword to use as evidence
                    for para in paragraphs:
                        if keyword.lower() in para.lower():
                            # Clean up the paragraph to use as evidence
                            evidence = para.replace('\n', ' ')
                            # Truncate if it's too long
                            if len(evidence) > 500:
                                evidence = evidence[:500] + "..."
                            break
                    break # Stop searching other keywords for this variable if we found one
            
            if found and evidence:
                results[code] = (1, f"Found evidence for {details['name']}: \"{evidence}\"")
            else:
                results[code] = (0, "Not disclosed or insufficient evidence.")
                
        return results

    def process_document(self, doc_id: int, file_path: str) -> bool:
        """
        Main processing function.
        Extracts text, calculates scores, and saves to database.
        """
        document = self.db.query(Document).filter(Document.id == doc_id).first()
        if not document:
            return False

        # 1. Extract Text
        text = self.extract_text_from_pdf(file_path)
        if not text:
            document.error_message = "Failed to extract text from PDF."
            self.db.commit()
            return False

        # 2. Analyze Text
        analysis_results = self.analyze_text_for_variables(text)

        # 3. Calculate Scores
        # Env Score = (Sum E1..E5 / 5) * 100
        env_sum = sum(analysis_results[f"E{i}"][0] for i in range(1, 6))
        env_score = (env_sum / 5.0) * 100.0

        # Soc Score = (Sum S1..S5 / 5) * 100
        soc_sum = sum(analysis_results[f"S{i}"][0] for i in range(1, 6))
        soc_score = (soc_sum / 5.0) * 100.0

        # Gov Score = (Sum G1..G7 / 7) * 100
        gov_sum = sum(analysis_results[f"G{i}"][0] for i in range(1, 8))
        gov_score = (gov_sum / 7.0) * 100.0

        # Overall = (Env + Soc + Gov) / 3
        esg_readiness_score = (env_score + soc_score + gov_score) / 3.0

        # 4. Save to Database
        # Check if an assessment already exists for this financial year
        assessment = self.db.query(ESGAssessment).filter(
            ESGAssessment.company_id == document.company_id,
            ESGAssessment.financial_year == document.financial_year
        ).first()

        if not assessment:
            assessment = ESGAssessment(
                company_id=document.company_id,
                financial_year=document.financial_year,
                status="PENDING_REVIEW"
            )
            self.db.add(assessment)
            self.db.flush() # To get the assessment ID

        # Update assessment scores
        assessment.environmental_score = round(env_score, 2)
        assessment.social_score = round(soc_score, 2)
        assessment.governance_score = round(gov_score, 2)
        assessment.esg_readiness_score = round(esg_readiness_score, 2)
        assessment.status = "PENDING_REVIEW"

        # Clear old evidence and add new
        self.db.query(ESGEvidence).filter(ESGEvidence.assessment_id == assessment.id).delete()
        
        for code, (score, evidence_text) in analysis_results.items():
            evidence = ESGEvidence(
                assessment_id=assessment.id,
                company_id=document.company_id,
                indicator_code=code,
                score=score,
                evidence_text=evidence_text,
                source_document_id=document.id
            )
            self.db.add(evidence)

        # Update Integrated Assessment if Financial Assessment exists
        from app.models.assessment import FinancialAssessment, IntegratedAssessment
        fin_assessment = self.db.query(FinancialAssessment).filter(
            FinancialAssessment.company_id == document.company_id,
            FinancialAssessment.financial_year == document.financial_year
        ).first()
        
        if fin_assessment and fin_assessment.financial_compliance_score is not None:
            integrated_score = (assessment.esg_readiness_score + fin_assessment.financial_compliance_score) / 2.0
            
            if integrated_score >= 90.0:
                category = "Excellent"
            elif integrated_score >= 80.0:
                category = "Very Good"
            elif integrated_score >= 70.0:
                category = "Good"
            elif integrated_score >= 60.0:
                category = "Satisfactory"
            elif integrated_score >= 50.0:
                category = "Needs Improvement"
            else:
                category = "Poor"
                
            integrated = self.db.query(IntegratedAssessment).filter(
                IntegratedAssessment.company_id == document.company_id,
                IntegratedAssessment.financial_year == document.financial_year
            ).first()
            
            if not integrated:
                integrated = IntegratedAssessment(
                    company_id=document.company_id,
                    financial_year=document.financial_year
                )
                self.db.add(integrated)
                
            integrated.esg_assessment_id = assessment.id
            integrated.financial_assessment_id = fin_assessment.id
            integrated.integrated_score = round(integrated_score, 2)
            integrated.performance_category = category

        self.db.commit()
        return True
