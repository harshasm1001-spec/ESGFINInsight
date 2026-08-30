from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.core.deps import get_db, get_current_user
from app.core.security import verify_password, create_access_token, create_refresh_token, get_password_hash
from app.models.user import User
from app.models.company import Company
from app.schemas.user import UserResponse, Token, PublicUserCreate
from app.schemas.company import CompanyCreate, CompanyResponse

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=Token)
def login(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    user = db.query(User).filter(
        or_(User.email == form_data.username, User.username == form_data.username)
    ).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email/username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
        
    # If the user belongs to a company, ensure the company is ACTIVE
    if user.company_id:
        company = db.query(Company).filter(Company.id == user.company_id).first()
        if company and company.status != "ACTIVE":
            raise HTTPException(status_code=403, detail="Company is not active yet.")

    # Audit log
    from app.models.report import ReportAuditLog
    log_entry = ReportAuditLog(
        user_id=user.id,
        action="LOGIN",
        entity_type="USER",
        entity_id=user.id
    )
    db.add(log_entry)
    db.commit()

    return {
        "access_token": create_access_token(subject=user.id),
        "refresh_token": create_refresh_token(subject=user.id),
        "token_type": "bearer"
    }

@router.post("/company/register", response_model=CompanyResponse)
def register_company(data: CompanyCreate, db: Session = Depends(get_db)):
    # Check uniqueness
    if db.query(Company).filter(Company.company_code == data.company_code).first():
        raise HTTPException(status_code=400, detail="Company code already exists")
    if db.query(Company).filter(Company.company_name == data.company_name).first():
        raise HTTPException(status_code=400, detail="Company name already exists")
    if db.query(User).filter(User.email == data.admin_email).first():
        raise HTTPException(status_code=400, detail="Admin email already exists")

    # Create Company
    company = Company(
        company_code=data.company_code,
        company_name=data.company_name,
        cin=data.cin,
        gst_number=data.gst_number,
        pan=data.pan,
        fssai=data.fssai,
        sector=data.sector,
        industry=data.industry,
        website=data.website,
        email=data.email,
        phone=data.phone,
        registered_address=data.registered_address,
        corporate_address=data.corporate_address,
        state=data.state,
        country=data.country,
        status="ACTIVE"  # Changed from PENDING_APPROVAL for seamless demo testing
    )
    db.add(company)
    db.commit()
    db.refresh(company)
    
    # Create Company Admin
    admin = User(
        full_name=data.admin_full_name,
        email=data.admin_email,
        hashed_password=get_password_hash(data.admin_password),
        role="COMPANY_CEO",
        company_id=company.id
    )
    db.add(admin)
    db.commit()
    
    return company

@router.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

@router.post("/public/register", response_model=UserResponse)
def register_public_viewer(data: PublicUserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    if db.query(User).filter(User.username == data.username).first():
        raise HTTPException(status_code=400, detail="Username already registered")
        
    viewer = User(
        username=data.username,
        full_name=data.full_name,
        email=data.email,
        mobile_number=data.mobile_number,
        hashed_password=get_password_hash(data.password),
        role="VIEWER"
    )
    db.add(viewer)
    db.commit()
    db.refresh(viewer)
    
    return viewer
