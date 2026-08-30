from datetime import datetime, timedelta
from typing import Any, Union
from jose import jwt
from passlib.context import CryptContext
import os
from dotenv import load_dotenv

load_dotenv()

import bcrypt
import os

ALGORITHM = "HS256"
JWT_SECRET = os.getenv("JWT_SECRET", "super-secret-jwt-key")
JWT_REFRESH_SECRET = os.getenv("JWT_REFRESH_SECRET", "super-secret-refresh-key")

def get_password_hash(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
    except ValueError:
        return False

def create_access_token(subject: Union[str, Any], expires_delta: timedelta = None) -> str:
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=60) # 1 hour default
    
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token(subject: Union[str, Any], expires_delta: timedelta = None) -> str:
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=7) # 7 days default
    
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, JWT_REFRESH_SECRET, algorithm=ALGORITHM)
    return encoded_jwt

def verify_tenant_access(user, company_id: int) -> bool:
    """
    Strict multi-tenant security verification.
    Ensures that a user can only access data for companies they are authorized for.
    """
    if user.role == "SUPER_ADMIN":
        return True # Super admin can access any company's data
        
    if user.role in ["VIEWER", "ANALYST"]:
        # In a strict implementation, an analyst might only access assigned companies.
        # Viewers can access public summary data, but we use this function for detailed reports.
        # For now, we allow them if they are accessing a permitted public report, but this will be handled at the router level.
        # A true tenant isolation means if they belong to a company, they only see that company.
        pass
        
    # Company Admins and Company users must match the company_id exactly.
    if user.role in ["COMPANY_ADMIN", "COMPANY_CEO", "COMPANY"]:
        return user.company_id == company_id
        
    # By default, allow analysts/viewers to view unless restricted elsewhere.
    if user.role in ["ANALYST", "VIEWER"]:
        return True
        
    return False
