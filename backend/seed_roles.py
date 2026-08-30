import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

def seed_other_roles():
    db = SessionLocal()
    try:
        if not db.query(User).filter(User.email == "analyst@esgfin.com").first():
            analyst = User(
                email="analyst@esgfin.com",
                hashed_password=get_password_hash("password123"),
                full_name="ESGFIN Analyst",
                role="ANALYST",
                is_active=True
            )
            db.add(analyst)
            
        if not db.query(User).filter(User.email == "viewer@esgfin.com").first():
            viewer = User(
                email="viewer@esgfin.com",
                hashed_password=get_password_hash("password123"),
                full_name="ESGFIN Viewer",
                role="VIEWER",
                is_active=True
            )
            db.add(viewer)
            
        db.commit()
        print("Analyst and Viewer accounts created successfully.")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_other_roles()
