from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)


from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.company_report_service import (
    generate_company_report
)





router = APIRouter(

    prefix="/company",

    tags=["Company Reports"]

)





@router.get("/report/{company_id}")

def download_company_report(

    company_id:int,

    db:Session = Depends(get_db)

):


    try:


        report = generate_company_report(

            db=db,

            company_id=company_id

        )


        return {


            "message":

            "Company Report Generated Successfully",



            "report":

            report


        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )