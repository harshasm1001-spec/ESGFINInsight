from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.company_dashboard_service import (
    get_company_dashboard
)





router = APIRouter(

    prefix="/company",

    tags=["Company Workflow"]

)





# ---------------------------------------------------------
# Company Dashboard
# ---------------------------------------------------------

@router.get("/dashboard/{company_id}")

def company_dashboard(

    company_id:int,

    db:Session = Depends(get_db)

):


    try:


        dashboard = get_company_dashboard(

            db=db,

            company_id=company_id

        )


        return {


            "message":

            "Company Dashboard Retrieved Successfully",



            "dashboard":

            dashboard


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )