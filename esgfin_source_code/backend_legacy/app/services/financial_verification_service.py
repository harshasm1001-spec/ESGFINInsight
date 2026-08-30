from datetime import datetime

from sqlalchemy.orm import Session


from app.models.financial_recommendation import (
    FinancialRecommendation
)

from app.models.financial_verification import (
    FinancialVerification
)





# ---------------------------------------------------------
# Create Financial Verification Records
# ---------------------------------------------------------

def create_financial_verification(

    db: Session,

    company_id: int

):


    recommendations = (

        db.query(FinancialRecommendation)

        .filter(

            FinancialRecommendation.company_id == company_id

        )

        .all()

    )


    if not recommendations:


        raise Exception(

            "Financial recommendations not found"

        )



    records = []



    for recommendation in recommendations:


        verification = FinancialVerification(


            company_id=company_id,


            recommendation_id=recommendation.id,


            ai_status="Generated",


            analyst_status="Pending"

        )


        db.add(verification)

        records.append(verification)



    db.commit()



    return records





# ---------------------------------------------------------
# Approve Verification
# ---------------------------------------------------------

def approve_financial_verification(

    db: Session,

    verification_id: int,

    comment: str = None

):


    record = (

        db.query(FinancialVerification)

        .filter(

            FinancialVerification.id == verification_id

        )

        .first()

    )


    if not record:


        raise Exception(

            "Verification record not found"

        )



    record.analyst_status = "Approved"

    record.analyst_comment = comment

    record.verified_at = datetime.utcnow()



    db.commit()

    db.refresh(record)



    return record





# ---------------------------------------------------------
# Reject Verification
# ---------------------------------------------------------

def reject_financial_verification(

    db: Session,

    verification_id: int,

    comment: str = None

):


    record = (

        db.query(FinancialVerification)

        .filter(

            FinancialVerification.id == verification_id

        )

        .first()

    )


    if not record:


        raise Exception(

            "Verification record not found"

        )



    record.analyst_status = "Rejected"

    record.analyst_comment = comment

    record.verified_at = datetime.utcnow()



    db.commit()

    db.refresh(record)



    return record