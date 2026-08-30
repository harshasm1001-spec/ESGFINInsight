from sqlalchemy.orm import Session

from app.models.role import Role


def get_role_by_name(db: Session, name: str):
    return (
        db.query(Role)
        .filter(Role.name == name)
        .first()
    )


def get_all_roles(db: Session):
    return (
        db.query(Role)
        .order_by(Role.id)
        .all()
    )


def create_role(
    db: Session,
    name: str,
    description: str,
):
    role = Role(
        name=name,
        description=description,
    )

    db.add(role)
    db.commit()
    db.refresh(role)

    return role