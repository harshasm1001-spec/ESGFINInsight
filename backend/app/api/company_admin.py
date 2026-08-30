from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.deps import get_db, get_current_company_admin
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from app.core.security import get_password_hash

router = APIRouter(prefix="/company/users", tags=["company"])

@router.get("", response_model=list[UserResponse])
def list_company_users(db: Session = Depends(get_db), current_admin=Depends(get_current_company_admin)):
    users = db.query(User).filter(User.company_id == current_admin.company_id).all()
    # Admins can see analysts, CEOs can see admins and analysts.
    if current_admin.role == "COMPANY_ADMIN":
        return [u for u in users if u.role in ["ANALYST", "VIEWER"]]
    return users

@router.post("", response_model=UserResponse)
def create_user(user_in: UserCreate, db: Session = Depends(get_db), current_admin=Depends(get_current_company_admin)):
    allowed_roles = ["ANALYST", "VIEWER"]
    if current_admin.role in ["SUPER_ADMIN", "COMPANY_CEO"]:
        allowed_roles.append("COMPANY_ADMIN")
        
    if user_in.role not in allowed_roles:
        raise HTTPException(status_code=400, detail=f"User with role {current_admin.role} cannot create {user_in.role}")
        
    if db.query(User).filter(User.email == user_in.email).first():
        raise HTTPException(status_code=400, detail="User with this email already exists")
        
    new_user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        hashed_password=get_password_hash(user_in.password),
        role=user_in.role,
        company_id=current_admin.company_id,
        is_active=True
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db), current_admin=Depends(get_current_company_admin)):
    user = db.query(User).filter(User.id == user_id, User.company_id == current_admin.company_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    if current_admin.role == "COMPANY_ADMIN" and user.role in ["COMPANY_CEO", "COMPANY_ADMIN"]:
        if user.id != current_admin.id:
            raise HTTPException(status_code=403, detail="Cannot edit CEO or other Admins")
            
    if user_in.full_name:
        user.full_name = user_in.full_name
    if user_in.password:
        user.hashed_password = get_password_hash(user_in.password)
    db.commit()
    db.refresh(user)
    return user

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_company_admin)):
    user = db.query(User).filter(User.id == user_id, User.company_id == current_admin.company_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    if current_admin.role == "COMPANY_ADMIN" and user.role in ["COMPANY_CEO", "COMPANY_ADMIN"]:
        raise HTTPException(status_code=403, detail="Cannot delete CEO or other Admins")
        
    if user.id == current_admin.id:
        raise HTTPException(status_code=400, detail="Cannot delete yourself")
        
    user.is_active = False
    db.commit()
    return {"message": "User deactivated successfully"}
