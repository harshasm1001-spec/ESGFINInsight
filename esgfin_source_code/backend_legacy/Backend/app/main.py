from fastapi import FastAPI, Depends
from sqlalchemy import text

from app.database.session import engine
from app.api.auth import router as auth_router

from app.core.dependencies import get_current_user
from app.core.roles import (
    admin_required,
    analyst_required,
    company_required,
    viewer_required,
)

from app.models.user import User

app = FastAPI(
    title="ESGFIN Insight API",
    version="1.0.0",
    description="Integrated Financial Compliance & ESG Readiness Assessment Platform",
)

app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to ESGFIN Insight API"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }


@app.get("/db-test")
def db_test():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "database": "Connected Successfully"
        }

    except Exception as e:
        return {
            "database": "Connection Failed",
            "error": str(e)
        }


@app.get("/me")
def current_user(
    user: User = Depends(get_current_user)
):
    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "role": user.role,
        "is_active": user.is_active,
    }


# -------------------------
# RBAC TEST ENDPOINTS
# -------------------------

@app.get("/admin")
def admin_dashboard(
    user: User = Depends(admin_required)
):
    return {
        "message": "Welcome Admin",
        "user": user.full_name,
    }


@app.get("/analyst")
def analyst_dashboard(
    user: User = Depends(analyst_required)
):
    return {
        "message": "Welcome Analyst",
        "user": user.full_name,
    }


@app.get("/company")
def company_dashboard(
    user: User = Depends(company_required)
):
    return {
        "message": "Welcome Company",
        "user": user.full_name,
    }


@app.get("/viewer")
def viewer_dashboard(
    user: User = Depends(viewer_required)
):
    return {
        "message": "Welcome Viewer",
        "user": user.full_name,
    }