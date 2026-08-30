from datetime import datetime

from sqlalchemy.orm import Session


from app.models.analyst_review import AnalystReview





def update_review(

    db: Session,

    review_id: int,

    status: str,

    comments: str

):


    review = (

        db.query(AnalystReview)

        .filter(

            AnalystReview.id == review_id

        )

        .first()

    )


    if not review:

        raise Exception(

            "Review not found"

        )



    review.status = status


    review.analyst_comments = comments



    if status == "Completed":


        review.submitted_at = datetime.utcnow()



    db.commit()


    db.refresh(review)



    return review