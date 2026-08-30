from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db

from app.schemas.company import (
    CompanyCreate,
    CompanyUpdate,
    CompanyResponse,
)

from app.services.company_service import (
    create_company,
    get_company,
    get_company_by_name,
    get_company_by_cin,
    get_all_companies,
    update_company,
    activate_company,
    deactivate_company,
)

router = APIRouter(
    prefix="/companies",
    tags=["Company Management"],
)


# ---------------------------------------------------------
# Create Company
# ---------------------------------------------------------
@router.post(
    "/",
    response_model=CompanyResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_company(
    company: CompanyCreate,
    db: Session = Depends(get_db),
):

    if get_company_by_name(db, company.company_name):
        raise HTTPException(
            status_code=400,
            detail="Company name already exists."
        )

    if get_company_by_cin(db, company.cin):
        raise HTTPException(
            status_code=400,
            detail="CIN already exists."
        )

    return create_company(db, company)


# ---------------------------------------------------------
# Get All Companies
# ---------------------------------------------------------
@router.get(
    "/",
    response_model=list[CompanyResponse],
)
def list_companies(
    db: Session = Depends(get_db),
):
    return get_all_companies(db)


# ---------------------------------------------------------
# Get Company by ID
# ---------------------------------------------------------
@router.get(
    "/{company_id}",
    response_model=CompanyResponse,
)
def company_details(
    company_id: int,
    db: Session = Depends(get_db),
):

    company = get_company(db, company_id)

    if company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found."
        )

    return company


# ---------------------------------------------------------
# Update Company
# ---------------------------------------------------------
@router.put(
    "/{company_id}",
    response_model=CompanyResponse,
)
def edit_company(
    company_id: int,
    company: CompanyUpdate,
    db: Session = Depends(get_db),
):

    db_company = get_company(db, company_id)

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found."
        )

    return update_company(
        db,
        db_company,
        company,
    )


# ---------------------------------------------------------
# Deactivate Company
# ---------------------------------------------------------
@router.put(
    "/{company_id}/deactivate",
    response_model=CompanyResponse,
)
def deactivate_company_api(
    company_id: int,
    db: Session = Depends(get_db),
):

    db_company = get_company(db, company_id)

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found."
        )

    return deactivate_company(
        db,
        db_company,
    )


# ---------------------------------------------------------
# Activate Company
# ---------------------------------------------------------
@router.put(
    "/{company_id}/activate",
    response_model=CompanyResponse,
)
def activate_company_api(
    company_id: int,
    db: Session = Depends(get_db),
):

    db_company = get_company(db, company_id)

    if db_company is None:
        raise HTTPException(
            status_code=404,
            detail="Company not found."
        )

    return activate_company(
        db,
        db_company,
    )