from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.analyst_review_service import (

    create_review,

    get_assigned_companies,

    submit_review

)





router = APIRouter(

    prefix="/analyst",

    tags=["Analyst Workflow"]

)





# ---------------------------------------------------------
# Create Analyst Review Assignment
# ---------------------------------------------------------

@router.post("/create-review")
def assign_review(

    company_id: int,

    analyst_id: int,

    assessment_type: str,

    db: Session = Depends(get_db)

):


    try:


        review = create_review(

            db=db,

            company_id=company_id,

            analyst_id=analyst_id,

            assessment_type=assessment_type

        )


        return {


            "message":

            "Company Assigned Successfully",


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








# ---------------------------------------------------------
# View Assigned Companies
# ---------------------------------------------------------

@router.get("/{analyst_id}/assigned-companies")
def assigned_companies(

    analyst_id: int,

    db: Session = Depends(get_db)

):


    try:


        reviews = get_assigned_companies(

            db=db,

            analyst_id=analyst_id

        )



        return {


            "analyst_id":

            analyst_id,


            "total_assigned":

            len(reviews),



            "companies":

            [

                {


                    "review_id":

                    review.id,


                    "company_id":

                    review.company_id,


                    "assessment_type":

                    review.assessment_type,


                    "status":

                    review.status


                }


                for review in reviews

            ]

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )








# ---------------------------------------------------------
# Submit Analyst Review
# ---------------------------------------------------------

@router.put("/submit-review/{review_id}")
def submit_analyst_review(

    review_id: int,

    comments: str,

    db: Session = Depends(get_db)

):


    try:


        review = submit_review(

            db=db,

            review_id=review_id,

            comments=comments

        )


        return {


            "message":

            "Review Submitted Successfully",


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