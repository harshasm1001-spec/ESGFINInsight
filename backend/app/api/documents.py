from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_user
from app.models.user import User
from app.models.document import Document
from app.schemas.document import DocumentResponse
import os
import hashlib
import uuid
from dotenv import load_dotenv

load_dotenv()
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("", response_model=DocumentResponse)
async def upload_document(
    financial_year: str = Form(...),
    document_type: str = Form(...),
    company_id: int = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    target_company_id = current_user.company_id
    if current_user.role == "SUPER_ADMIN":
        if not company_id:
            raise HTTPException(status_code=400, detail="Super Admin must specify a company_id")
        target_company_id = company_id
    elif not target_company_id:
        raise HTTPException(status_code=403, detail="User must belong to a company to upload documents")
        
    # Read file content to hash
    content = await file.read()
    file_hash = hashlib.sha256(content).hexdigest()
    
    # Duplicate check
    existing_doc = db.query(Document).filter(
        Document.file_hash == file_hash,
        Document.company_id == target_company_id
    ).first()
    
    if existing_doc:
        # If it already exists, delete the old record so we can re-upload and re-process it
        db.delete(existing_doc)
        db.commit()
        
    # Save file securely
    extension = os.path.splitext(file.filename)[1]
    stored_filename = f"{uuid.uuid4()}{extension}"
    stored_path = os.path.join(UPLOAD_DIR, stored_filename)
    
    with open(stored_path, "wb") as f:
        f.write(content)
        
    # Create DB entry
    doc = Document(
        financial_year=financial_year,
        document_type=document_type,
        original_filename=file.filename,
        stored_filename=stored_filename,
        file_size=len(content),
        mime_type=file.content_type,
        file_hash=file_hash,
        uploaded_by_id=current_user.id,
        company_id=target_company_id,
        processing_status="QUEUED"
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    
    # Since we are running locally without a Celery worker setup,
    # we will run the processing synchronously so you get instant results.
    from app.services.processing_service import process_document_task
    # Call directly instead of .delay()
    process_document_task(doc.id)
    
    return doc

@router.get("", response_model=list[DocumentResponse])
def list_documents(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role in ["SUPER_ADMIN", "VIEWER"]:
        return db.query(Document).all()
    if not current_user.company_id:
        return []
    return db.query(Document).filter(Document.company_id == current_user.company_id).all()
