from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ProcessingQueueBase(BaseModel):
    document_id: int


class ProcessingQueueCreate(ProcessingQueueBase):
    pass


class ProcessingQueueUpdate(BaseModel):
    status: Optional[str] = None
    remarks: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


class ProcessingQueueResponse(ProcessingQueueBase):
    id: int
    queue_code: str

    status: str

    created_at: datetime
    started_at: Optional[datetime]
    completed_at: Optional[datetime]

    remarks: Optional[str]

    model_config = ConfigDict(
        from_attributes=True
    )