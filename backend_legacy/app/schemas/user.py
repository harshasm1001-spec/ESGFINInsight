from pydantic import BaseModel, EmailStr

from app.schemas.role import RoleResponse


class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    is_active: bool
    role: RoleResponse

    model_config = {
        "from_attributes": True
    }