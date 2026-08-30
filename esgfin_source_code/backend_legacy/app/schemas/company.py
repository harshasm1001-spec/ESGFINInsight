from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Optional


# -----------------------------
# Base Schema
# -----------------------------
class CompanyBase(BaseModel):
    company_name: str
    cin: str
    sector: str
    industry: str

    website: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

    headquarters: Optional[str] = None
    state: Optional[str] = None
    country: str = "India"

    financial_year: str


# -----------------------------
# Create Company
# -----------------------------
class CompanyCreate(CompanyBase):
    pass


# -----------------------------
# Update Company
# -----------------------------
class CompanyUpdate(BaseModel):
    company_name: Optional[str] = None
    cin: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None

    website: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

    headquarters: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None

    financial_year: Optional[str] = None

    status: Optional[str] = None


# -----------------------------
# Response Schema
# -----------------------------
class CompanyResponse(CompanyBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company_code: str

    brsr_uploaded: bool
    financial_uploaded: bool

    status: str