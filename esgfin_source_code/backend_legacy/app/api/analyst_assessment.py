from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.analyst_assessment_service import (
    get_company_assessment_summary
)





router = APIRouter(

    prefix="/analyst",

    tags=["Analyst Assessment Review"]

)





# ---------------------------------------------------------
# View Company Assessment Summary
# ---------------------------------------------------------

@router.get("/company/{company_id}/assessment")
def view_company_assessment(

    company_id: int,

    db: Session = Depends(get_db)

):


    try:


        assessment = get_company_assessment_summary(

            db=db,

            company_id=company_id

        )


        return {


            "message":

            "Assessment Summary Retrieved Successfully",



            "assessment":

            assessment


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )