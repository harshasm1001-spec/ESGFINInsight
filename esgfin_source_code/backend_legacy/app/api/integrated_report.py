from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.integrated_report_service import (
    generate_integrated_report
)





router = APIRouter(

    prefix="/integrated-report",

    tags=["AI Integrated ESGFIN Reporting"]

)







# ---------------------------------------------------------
# Generate Complete ESGFIN Report
# ---------------------------------------------------------

@router.get("/{company_id}")

def get_integrated_report(

    company_id: int,

    document_id: int,

    db: Session = Depends(get_db)

):


    try:


        report = generate_integrated_report(

            db=db,

            company_id=company_id,

            document_id=document_id

        )



        return {


            "message":

            "Integrated ESGFIN Report Generated",



            "report":

            report


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )