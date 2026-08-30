from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


# ---------------------------------
# Generate Company Code
# ---------------------------------
def generate_company_code(db: Session) -> str:
    total = db.query(func.count(Company.id)).scalar() or 0
    return f"COMP{total + 1:04d}"


# ---------------------------------
# Get Company by ID
# ---------------------------------
def get_company(db: Session, company_id: int):
    return (
        db.query(Company)
        .filter(Company.id == company_id)
        .first()
    )


# ---------------------------------
# Get Company by Name
# ---------------------------------
def get_company_by_name(db: Session, company_name: str):
    return (
        db.query(Company)
        .filter(Company.company_name == company_name)
        .first()
    )


# ---------------------------------
# Get Company by CIN
# ---------------------------------
def get_company_by_cin(db: Session, cin: str):
    return (
        db.query(Company)
        .filter(Company.cin == cin)
        .first()
    )


# ---------------------------------
# Get All Companies
# ---------------------------------
def get_all_companies(db: Session):
    return (
        db.query(Company)
        .order_by(Company.company_name)
        .all()
    )


# ---------------------------------
# Create Company
# ---------------------------------
def create_company(db: Session, company: CompanyCreate):

    db_company = Company(
        company_code=generate_company_code(db),
        company_name=company.company_name,
        cin=company.cin,
        sector=company.sector,
        industry=company.industry,
        website=company.website,
        email=company.email,
        phone=company.phone,
        headquarters=company.headquarters,
        state=company.state,
        country=company.country,
        financial_year=company.financial_year,
    )

    db.add(db_company)
    db.commit()
    db.refresh(db_company)

    return db_company


# ---------------------------------
# Update Company
# ---------------------------------
def update_company(
    db: Session,
    db_company: Company,
    company: CompanyUpdate,
):

    updates = company.model_dump(exclude_unset=True)

    for key, value in updates.items():
        setattr(db_company, key, value)

    db.commit()
    db.refresh(db_company)

    return db_company


# ---------------------------------
# Deactivate Company
# ---------------------------------
def deactivate_company(
    db: Session,
    db_company: Company,
):

    db_company.status = "Inactive"

    db.commit()
    db.refresh(db_company)

    return db_company


# ---------------------------------
# Activate Company
# ---------------------------------
def activate_company(
    db: Session,
    db_company: Company,
):

    db_company.status = "Active"

    db.commit()
    db.refresh(db_company)

    return db_company