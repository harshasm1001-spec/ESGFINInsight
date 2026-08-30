from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate

from app.core.security import hash_password
from app.services.role_service import get_role_by_name


def get_user_by_email(
    db: Session,
    email: str,
):
    return (
        db.query(User)
        .filter(User.email == email)
        .first()
    )


def create_user(
    db: Session,
    user: UserCreate,
):
    role = get_role_by_name(
        db,
        user.role,
    )

    if role is None:
        raise ValueError(
            f"Role '{user.role}' does not exist."
        )

    db_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hash_password(user.password),
        role_id=role.id,
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user