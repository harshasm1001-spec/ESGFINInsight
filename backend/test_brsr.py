import os
import sys
import shutil

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database.session import SessionLocal
from app.models.document import Document
from app.models.user import User
from app.models.company import Company
from app.services.brsr_processor import BRSRProcessor

db = SessionLocal()

try:
    # Get or create a company
    company = db.query(Company).first()
    if not company:
        company = Company(name="Test Company", industry="Tech")
        db.add(company)
        db.commit()

    # Get a user
    user = db.query(User).first()
    
    # Check if a document already exists to avoid clutter, or just create one
    test_file = r"C:\Users\Gunav_S\Downloads\Chethan project\BRSR Reports\2024 - 25 (HATSUN_01082025180108_BRSR31Mar2025.pdf"
    
    # Ensure uploads dir exists
    upload_dir = "uploads"
    os.makedirs(upload_dir, exist_ok=True)
    stored_name = "test_brsr.pdf"
    shutil.copy(test_file, os.path.join(upload_dir, stored_name))

    doc = Document(
        financial_year="2024-25",
        document_type="BSR Report",
        original_filename="HATSUN_BRSR.pdf",
        stored_filename=stored_name,
        file_size=os.path.getsize(test_file),
        mime_type="application/pdf",
        file_hash="mockhash123",
        uploaded_by_id=user.id if user else None,
        company_id=company.id,
        processing_status="PROCESSING"
    )
    db.add(doc)
    db.commit()

    print(f"Created Document ID: {doc.id}")

    processor = BRSRProcessor(db)
    success = processor.process_document(doc.id, os.path.join(upload_dir, stored_name))

    if success:
        print("Processing successful!")
        
        # Query results
        from app.models.assessment import ESGAssessment, ESGEvidence
        assessment = db.query(ESGAssessment).filter(ESGAssessment.company_id == company.id).first()
        print(f"ESG Readiness Score: {assessment.esg_readiness_score}")
        print(f"Env Score: {assessment.environmental_score}")
        print(f"Soc Score: {assessment.social_score}")
        print(f"Gov Score: {assessment.governance_score}")
        
        evidence = db.query(ESGEvidence).filter(ESGEvidence.assessment_id == assessment.id).all()
        for ev in evidence:
            print(f"{ev.indicator_code}: Score={ev.score}, Evidence: {ev.evidence_text[:100]}")
    else:
        print("Processing failed!")

finally:
    db.close()
