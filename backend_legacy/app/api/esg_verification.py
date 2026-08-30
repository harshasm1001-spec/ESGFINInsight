from datetime import datetime

from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.models.esg_verification import ESGVerification



router = APIRouter(

    prefix="/esg-verification",

    tags=["ESG Analyst Verification"]

)





# ---------------------------------------------------------
# Get ESG Verification Items
# ---------------------------------------------------------

@router.get("/{document_id}")
def get_verification_items(

    document_id: int,

    db: Session = Depends(get_db)

):


    records = (

        db.query(ESGVerification)

        .filter(

            ESGVerification.document_id == document_id

        )

        .all()

    )


    return {


        "document_id":

        document_id,


        "total_items":

        len(records),


        "verification_items":

        records

    }





# ---------------------------------------------------------
# Approve ESG Evidence
# ---------------------------------------------------------

@router.put("/{verification_id}/approve")
def approve_verification(

    verification_id: int,

    db: Session = Depends(get_db)

):


    record = (

        db.query(ESGVerification)

        .filter(

            ESGVerification.id == verification_id

        )

        .first()

    )



    if not record:


        raise HTTPException(

            status_code=404,

            detail="Verification record not found"

        )



    record.analyst_status = "Approved"

    record.verified_at = datetime.utcnow()



    db.commit()

    db.refresh(record)



    return {


        "message":

        "ESG Evidence Approved",


        "verification_id":

        verification_id,


        "status":

        record.analyst_status

    }





# ---------------------------------------------------------
# Reject ESG Evidence
# ---------------------------------------------------------

@router.put("/{verification_id}/reject")
def reject_verification(

    verification_id: int,

    db: Session = Depends(get_db)

):


    record = (

        db.query(ESGVerification)

        .filter(

            ESGVerification.id == verification_id

        )

        .first()

    )



    if not record:


        raise HTTPException(

            status_code=404,

            detail="Verification record not found"

        )



    record.analyst_status = "Rejected"

    record.verified_at = datetime.utcnow()



    db.commit()

    db.refresh(record)



    return {


        "message":

        "ESG Evidence Rejected",


        "verification_id":

        verification_id,


        "status":

        record.analyst_status

    }