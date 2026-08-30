import argparse
import sys
from app.database.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

def main():
    parser = argparse.ArgumentParser(description="Create a Super Admin user.")
    parser.add_argument("--email", required=True, help="Super Admin Email")
    parser.add_argument("--password", required=True, help="Super Admin Password")
    parser.add_argument("--name", required=True, help="Super Admin Full Name")
    
    args = parser.parse_args()
    
    db = SessionLocal()
    try:
        if db.query(User).filter(User.email == args.email).first():
            print("Error: User with this email already exists.")
            sys.exit(1)
            
        admin = User(
            email=args.email,
            hashed_password=get_password_hash(args.password),
            full_name=args.name,
            role="SUPER_ADMIN",
            is_active=True
        )
        db.add(admin)
        db.commit()
        print(f"Success: Super Admin {args.email} created successfully.")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
