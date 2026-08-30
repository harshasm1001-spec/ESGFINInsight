from sqlalchemy.orm import Session

from app.models.role import Role


def seed_roles(db: Session):
    roles = [
        ("Admin", "System Administrator"),
        ("Analyst", "ESG Analyst"),
        ("Company", "Company User"),
        ("Viewer", "Read Only User"),
    ]

    for name, description in roles:
        exists = (
            db.query(Role)
            .filter(Role.name == name)
            .first()
        )

        if not exists:
            db.add(
                Role(
                    name=name,
                    description=description,
                )
            )

    db.commit()