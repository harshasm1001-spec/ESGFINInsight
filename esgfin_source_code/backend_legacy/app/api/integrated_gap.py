from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.integrated_gap_service import (
    generate_integrated_gaps
)





router = APIRouter(

    prefix="/integrated-gap",

    tags=["Integrated ESGFIN Gap Analysis"]

)





# ---------------------------------------------------------
# Generate Integrated Gap Analysis
# ---------------------------------------------------------

@router.get("/{company_id}/generate")
def generate_integrated_gap_analysis(


    company_id: int,


    document_id: int,


    db: Session = Depends(get_db)

):


    try:


        gaps = generate_integrated_gaps(

            db=db,

            company_id=company_id,

            document_id=document_id

        )



        return {


            "message":

            "Integrated Gap Analysis Generated",



            "company_id":

            company_id,



            "total_gaps":

            len(gaps),



            "gaps":

            gaps


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )