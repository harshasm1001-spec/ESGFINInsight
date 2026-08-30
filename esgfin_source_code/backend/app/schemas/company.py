from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class CompanyBase(BaseModel):
    company_code: str
    company_name: str
    cin: Optional[str] = None
    gst_number: Optional[str] = None
    pan: Optional[str] = None
    fssai: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    registered_address: Optional[str] = None
    corporate_address: Optional[str] = None
    state: Optional[str] = None
    country: str = "India"

class CompanyCreate(CompanyBase):
    # During signup, they also provide their admin user details
    admin_full_name: str
    admin_email: EmailStr
    admin_password: str

class CompanyResponse(CompanyBase):
    id: int
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True
