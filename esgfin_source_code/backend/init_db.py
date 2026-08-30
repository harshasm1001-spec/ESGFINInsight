import sys
import os

# Ensure the app module is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database.session import engine, Base
# Import all models so metadata gets populated
from app.models.user import User
from app.models.company import Company
from app.models.document import Document
from app.models.assessment import ESGAssessment, FinancialAssessment, IntegratedAssessment

def init_db():
    print("Creating all tables in the database...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")

if __name__ == "__main__":
    init_db()
