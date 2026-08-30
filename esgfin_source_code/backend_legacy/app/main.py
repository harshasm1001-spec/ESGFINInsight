from fastapi import FastAPI, Depends

from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import text


from app.database.session import (
    engine,
    SessionLocal
)


from app.database.seeder import seed_roles

from app.database.esg_seeder import seed_esg_variables

from app.database.esg_keyword_seeder import seed_esg_keywords





# =======================================================
# API ROUTERS
# =======================================================


from app.api.auth import router as auth_router

from app.api.company import router as company_router

from app.api.document import router as document_router

from app.api.processing_queue import router as processing_queue_router



# ESG Engine

from app.api.esg_analysis import router as esg_analysis_router

from app.api.esg_score import router as esg_score_router





# Financial Engine

from app.api.financial_analysis import router as financial_analysis_router





# Verification Engines

from app.api.esg_verification import router as esg_verification_router

from app.api.financial_verification import router as financial_verification_router





# =======================================================
# Phase 9 - Integrated ESGFIN Engine
# =======================================================


from app.api.integrated_analysis import router as integrated_analysis_router

from app.api.ranking import router as ranking_router

from app.api.integrated_gap import router as integrated_gap_router

from app.api.integrated_report import router as integrated_report_router

from app.api.strategic_recommendation import router as strategic_recommendation_router





# =======================================================
# Phase 10 & 11 - Workflow Engines
# =======================================================


from app.api.analyst_review import router as analyst_review_router

from app.api.analyst_assessment import router as analyst_assessment_router

from app.api.analyst_update import router as analyst_update_router


# Phase 11 Admin Workflow

from app.api.admin_workflow import router as admin_workflow_router

# =======================================================
# Phase 12 - Company Workflow
# =======================================================

from app.api.company_dashboard import router as company_dashboard_router

from app.api.company_request import router as company_request_router

from app.api.company_report import router as company_report_router

# =======================================================
# Phase 14 - Reporting & Analytics
# =======================================================

from app.api.reporting import router as reporting_router

# =======================================================
# SECURITY
# =======================================================


from app.core.dependencies import get_current_user


from app.core.roles import (

    admin_required,

    analyst_required,

    company_required,

    viewer_required

)







# =======================================================
# MODELS
# =======================================================


from app.models.user import User







# =======================================================
# APPLICATION
# =======================================================


app = FastAPI(


    title="ESGFIN Insight API",


    version="1.0.0",


    description=

    "Integrated Financial Compliance & ESG Readiness Assessment Platform"


)
# =======================================================
# CORS CONFIGURATION
# Frontend React Connection
# =======================================================


app.add_middleware(

    CORSMiddleware,

 allow_origins=[
    "*"
],

    allow_credentials=True,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ],

)









# =======================================================
# STARTUP SERVICES
# =======================================================


@app.on_event("startup")

def startup():


    db = SessionLocal()


    try:


        seed_roles(db)


        seed_esg_variables(db)


        seed_esg_keywords(db)



    finally:


        db.close()









# =======================================================
# REGISTER API ROUTERS
# =======================================================



app.include_router(auth_router)


app.include_router(company_router)


app.include_router(document_router)


app.include_router(processing_queue_router)





# ESG Assessment Engine

app.include_router(esg_analysis_router)

app.include_router(esg_score_router)






# Financial Compliance Engine

app.include_router(financial_analysis_router)






# Verification Workflow

app.include_router(esg_verification_router)

app.include_router(financial_verification_router)








# =======================================================
# Phase 9 Integrated ESGFIN Engine
# =======================================================



# Integrated ESGFIN Score

app.include_router(integrated_analysis_router)



# Ranking & Benchmarking

app.include_router(ranking_router)



# Integrated Gap Analysis

app.include_router(integrated_gap_router)



# Strategic AI Recommendations

app.include_router(strategic_recommendation_router)



# Interactive Reporting

app.include_router(integrated_report_router)








# =======================================================
# Phase 10 Analyst Workflow
# =======================================================


app.include_router(analyst_review_router)


app.include_router(analyst_assessment_router)


app.include_router(analyst_update_router)








# =======================================================
# Phase 11 Admin Workflow
# =======================================================


app.include_router(admin_workflow_router)





# =======================================================
# Phase 12 Company Workflow
# =======================================================


app.include_router(company_dashboard_router)

app.include_router(company_request_router)

app.include_router(company_report_router)

# =======================================================
# Phase 13 - Viewer Workflow
# =======================================================


from app.api.viewer import router as viewer_router


app.include_router(viewer_router)





# =======================================================
# Phase 14 - Reporting & Analytics
# =======================================================


app.include_router(reporting_router)





# =======================================================
# Phase 14 - Reporting & Analytics
# =======================================================


app.include_router(reporting_router)






# =======================================================
# PUBLIC ENDPOINTS
# =======================================================



@app.get("/")

def root():


    return {


        "message":

        "Welcome to ESGFIN Insight API"


    }









@app.get("/health")

def health():


    return {


        "status":

        "Healthy"


    }









@app.get("/db-test")

def db_test():


    try:


        with engine.connect() as connection:


            connection.execute(

                text("SELECT 1")

            )


        return {


            "database":

            "Connected Successfully"


        }




    except Exception as e:


        return {


            "database":

            "Connection Failed",


            "error":

            str(e)


        }









# =======================================================
# CURRENT USER
# =======================================================


@app.get("/me")

def current_user(


    user: User = Depends(get_current_user)

):


    return {


        "id":

        user.id,


        "full_name":

        user.full_name,


        "email":

        user.email,


        "role":

        user.role.name,


        "is_active":

        user.is_active


    }









# =======================================================
# ROLE TEST ENDPOINTS
# =======================================================



@app.get("/admin")

def admin_dashboard(


    user: User = Depends(admin_required)

):


    return {


        "message":

        "Welcome Admin",


        "user":

        user.full_name,


        "role":

        user.role.name


    }









@app.get("/analyst")

def analyst_dashboard(


    user: User = Depends(analyst_required)

):


    return {


        "message":

        "Welcome Analyst",


        "user":

        user.full_name,


        "role":

        user.role.name


    }









@app.get("/company")

def company_dashboard(


    user: User = Depends(company_required)

):


    return {


        "message":

        "Welcome Company",


        "user":

        user.full_name,


        "role":

        user.role.name


    }









@app.get("/viewer")

def viewer_dashboard(


    user: User = Depends(viewer_required)

):


    return {


        "message":

        "Welcome Viewer",


        "user":

        user.full_name,


        "role":

        user.role.name


    }