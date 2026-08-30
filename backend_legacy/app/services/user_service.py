from sqlalchemy.orm import Session

from app.models.user import User
from app.models.role import Role

from app.schemas.user import UserCreate

from app.core.security import hash_password



def get_user_by_email(
    db: Session,
    email: str,
):

    return (
        db.query(User)
        .filter(User.email == email)
        .first()
    )





def get_role_by_name(
    db: Session,
    role_name: str,
):

    return (
        db.query(Role)
        .filter(
            Role.name.ilike(role_name)
        )
        .first()
    )







def create_user(
    db: Session,
    user: UserCreate,
):


    # Check existing email

    existing_user = get_user_by_email(
        db,
        user.email
    )


    if existing_user:

        raise ValueError(
            "Email already registered."
        )




    # Find role (case insensitive)

    role = get_role_by_name(
        db,
        user.role
    )



    if role is None:

        raise ValueError(
            f"Role '{user.role}' does not exist."
        )





    db_user = User(

        full_name=user.full_name,

        email=user.email,

        password=hash_password(
            user.password
        ),

        role_id=role.id,

    )



    db.add(db_user)

    db.commit()

    db.refresh(db_user)



    return db_user