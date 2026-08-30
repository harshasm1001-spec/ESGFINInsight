from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db

from app.services.esg_scoring_service import (
    calculate_esg_score
)

from app.models.esg_scores import ESGScore



router = APIRouter(
    prefix="/esg-score",
    tags=["ESG Score"]
)





# =====================================================
# GENERATE ESG FUSION SCORE
# Qualitative + Quantitative
# =====================================================


@router.post("/{document_id}")
def generate_esg_score(

    document_id: int,

    db: Session = Depends(get_db)

):

    try:

        result = calculate_esg_score(

            db,

            document_id

        )


        return {


            "message":

            "ESG Fusion Score Generated",


            "document_id":

            result.document_id,


            "qualitative_esg_score":

            result.qualitative_esg_score or 0,


            "quantitative_esg_score":

            result.quantitative_esg_score or 0,


            "environmental_score":

            result.environmental_score or 0,


            "social_score":

            result.social_score or 0,


            "governance_score":

            result.governance_score or 0,


            "final_esg_score":

            result.final_esg_score or 0


        }



    except Exception as e:


        print(

            "REAL ESG GENERATE ERROR:",

            repr(e)

        )


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )








# =====================================================
# GET SAVED ESG SCORE
# Does NOT recalculate
# =====================================================


@router.get("/{document_id}")
def get_esg_score(

    document_id: int,

    db: Session = Depends(get_db)

):


    try:


        result = (

            db.query(ESGScore)

            .filter(

                ESGScore.document_id == document_id

            )

            .order_by(

                ESGScore.id.desc()

            )

            .first()

        )



        if result is None:


            raise Exception(

                "ESG score not generated for this document"

            )



        return {



            "document_id":

            result.document_id,



            "qualitative_esg_score":

            result.qualitative_esg_score or 0,



            "quantitative_esg_score":

            result.quantitative_esg_score or 0,



            "environmental_score":

            result.environmental_score or 0,



            "social_score":

            result.social_score or 0,



            "governance_score":

            result.governance_score or 0,



            "final_esg_score":

            result.final_esg_score or 0,



            "esg_score":

            result.final_esg_score or 0


        }



    except Exception as e:


        print(

            "REAL ESG GET ERROR:",

            repr(e)

        )


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )