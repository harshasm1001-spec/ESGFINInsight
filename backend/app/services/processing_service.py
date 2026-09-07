from app.core.celery_app import celery_app
from app.database.session import SessionLocal
from app.models.document import Document
import time
import os

@celery_app.task(bind=True, max_retries=3)
def process_document_task(self, document_id: int):
    db = SessionLocal()
    try:
        doc = db.query(Document).filter(Document.id == document_id).first()
        if not doc:
            return "Document not found"
            
        doc.processing_status = "PROCESSING"
        db.commit()
        
        # Extract based on mime_type
        import os
        from app.services.extraction_service import extract_text_from_pdf, extract_data_from_excel
        from dotenv import load_dotenv
        load_dotenv()
        UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
        file_path = os.path.join(UPLOAD_DIR, doc.stored_filename)
        
        extracted_content = ""
        if doc.mime_type == "application/pdf":
            # If it's a BSR Report, process it specifically for ESG scoring
            if "BSR" in doc.document_type.upper() or "BRSR" in doc.document_type.upper() or "ESG" in doc.document_type.upper():
                from app.services.brsr_processor import BRSRProcessor
                processor = BRSRProcessor(db)
                success = processor.process_document(doc.id, file_path)
                if not success:
                    raise Exception("Failed to process BRSR document")
            else:
                extracted_content = extract_text_from_pdf(file_path)
        elif doc.mime_type in ["application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"]:
            excel_data = extract_data_from_excel(file_path)
            extracted_content = str(excel_data) # Simplified for prototype
            
        doc.processing_status = "COMPLETED"
        # In a real app we'd save extracted_content to an ESGEvidence record or text search DB
        db.commit()
        return f"Successfully processed document {document_id}"
    except Exception as e:
        db.rollback()
        # Ensure we capture the error state
        doc = db.query(Document).filter(Document.id == document_id).first()
        if doc:
            doc.processing_status = "FAILED"
            doc.error_message = str(e)
            db.commit()
        raise self.retry(exc=e, countdown=10)
    finally:
        db.close()
