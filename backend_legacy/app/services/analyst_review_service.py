from datetime import datetime

from sqlalchemy.orm import Session


from app.models.analyst_review import AnalystReview




def create_review(

    db: Session,

    company_id: int,

    analyst_id: int,

    assessment_type: str

):


    review = AnalystReview(

        company_id=company_id,

        analyst_id=analyst_id,

        assessment_type=assessment_type,

        status="Pending"

    )


    db.add(review)

    db.commit()

    db.refresh(review)


    return review





def get_assigned_companies(

    db: Session,

    analyst_id: int

):


    reviews = (

        db.query(AnalystReview)

        .filter(

            AnalystReview.analyst_id == analyst_id

        )

        .all()

    )


    return reviews





def submit_review(

    db: Session,

    review_id: int,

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



    review.status = "Submitted"

    review.analyst_comments = comments

    review.submitted_at = datetime.utcnow()



    db.commit()

    db.refresh(review)



    return review