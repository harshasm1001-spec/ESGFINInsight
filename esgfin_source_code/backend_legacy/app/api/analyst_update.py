from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.analyst_update_service import (
    update_review
)





router = APIRouter(

    prefix="/analyst",

    tags=["Analyst Review Update"]

)





@router.put("/update-review/{review_id}")

def update_analyst_review(

    review_id: int,

    status: str,

    comments: str,

    db: Session = Depends(get_db)

):


    try:


        review = update_review(

            db=db,

            review_id=review_id,

            status=status,

            comments=comments

        )


        return {


            "message":

            "Review Updated Successfully",


            "review_id":

            review.id,


            "status":

            review.status


        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )