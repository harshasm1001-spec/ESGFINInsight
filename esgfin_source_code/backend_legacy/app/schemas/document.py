from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.models.document import DocumentType


class DocumentBase(BaseModel):
    company_id: int
    document_type: DocumentType


class DocumentCreate(DocumentBase):
    pass


class DocumentUpdate(BaseModel):
    document_type: Optional[DocumentType] = None
    is_active: Optional[bool] = None


class DocumentResponse(DocumentBase):
    id: int
    document_code: str

    original_filename: str
    stored_filename: str
    file_path: str

    file_size: int
    file_extension: str

    uploaded_by: int
    upload_date: datetime

    is_active: bool

    model_config = ConfigDict(
        from_attributes=True
    )