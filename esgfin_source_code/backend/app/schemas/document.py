from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentBase(BaseModel):
    financial_year: str
    document_type: str

class DocumentCreate(DocumentBase):
    pass

class DocumentResponse(DocumentBase):
    id: int
    original_filename: str
    file_size: int
    mime_type: str
    processing_status: str
    error_message: Optional[str]
    company_id: int
    uploaded_by_id: Optional[int]
    created_at: datetime
    
    class Config:
        from_attributes = True
