from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.integrated_score_service import (
    generate_integrated_score
)



router = APIRouter(

    prefix="/integrated-analysis",

    tags=["AI Integrated ESGFIN Engine"]

)





# ---------------------------------------------------------
# Generate Integrated ESGFIN Score
# ---------------------------------------------------------

@router.post("/{company_id}/generate")
def generate_integrated_assessment(

    company_id: int,

    document_id: int,

    db: Session = Depends(get_db)

):


    try:


        result = generate_integrated_score(

            db=db,

            company_id=company_id,

            document_id=document_id

        )



        return {


            "message":

            "Integrated ESGFIN Assessment Generated",



            "company_id":

            result.company_id,



            "document_id":

            result.document_id,



            "esg_score":

            result.esg_score,



            "financial_score":

            result.financial_score,



            "integrated_esgfin_score":

            result.integrated_score,



            "performance_category":

            result.performance_category

        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )