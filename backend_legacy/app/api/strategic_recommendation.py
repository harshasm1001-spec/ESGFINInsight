from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.strategic_recommendation_service import (
    generate_strategic_recommendations
)





router = APIRouter(

    prefix="/strategic-recommendations",

    tags=["AI Strategic Recommendations"]

)





# ---------------------------------------------------------
# Generate Strategic Recommendations
# ---------------------------------------------------------

@router.post("/{company_id}/generate")
def generate_recommendations(

    company_id: int,

    db: Session = Depends(get_db)

):


    try:


        recommendations = generate_strategic_recommendations(

            db=db,

            company_id=company_id

        )



        return {


            "message":

            "Strategic AI Recommendations Generated",



            "company_id":

            company_id,



            "total_recommendations":

            len(recommendations),



            "recommendations":

            [

                {


                    "category":

                    recommendation.category,


                    "priority":

                    recommendation.priority,


                    "recommendation":

                    recommendation.recommendation


                }

                for recommendation in recommendations

            ]

        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )