from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.models.financial_verification import (
    FinancialVerification
)


from app.services.financial_verification_service import (
    create_financial_verification,
    approve_financial_verification,
    reject_financial_verification
)



router = APIRouter(

    prefix="/financial-verification",

    tags=["Financial Analyst Verification"]

)





# ---------------------------------------------------------
# Create Verification Records
# ---------------------------------------------------------

@router.post("/{company_id}/create")
def create_verification(

    company_id: int,

    db: Session = Depends(get_db)

):


    try:


        records = create_financial_verification(

            db=db,

            company_id=company_id

        )


        return {


            "message":

            "Financial Verification Created",


            "company_id":

            company_id,


            "total_records":

            len(records)

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





# ---------------------------------------------------------
# View Verification Items
# ---------------------------------------------------------

@router.get("/{company_id}")
def get_verification_records(

    company_id: int,

    db: Session = Depends(get_db)

):


    records = (

        db.query(FinancialVerification)

        .filter(

            FinancialVerification.company_id == company_id

        )

        .all()

    )


    return {


        "company_id":

        company_id,


        "total_records":

        len(records),


        "records": records

    }





# ---------------------------------------------------------
# Approve Financial Verification
# ---------------------------------------------------------

@router.put("/{verification_id}/approve")
def approve_verification(

    verification_id: int,

    comment: str = None,

    db: Session = Depends(get_db)

):


    try:


        result = approve_financial_verification(

            db=db,

            verification_id=verification_id,

            comment=comment

        )


        return {


            "message":

            "Financial Verification Approved",


            "verification_id":

            result.id,


            "status":

            result.analyst_status

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





# ---------------------------------------------------------
# Reject Financial Verification
# ---------------------------------------------------------

@router.put("/{verification_id}/reject")
def reject_verification(

    verification_id: int,

    comment: str = None,

    db: Session = Depends(get_db)

):


    try:


        result = reject_financial_verification(

            db=db,

            verification_id=verification_id,

            comment=comment

        )


        return {


            "message":

            "Financial Verification Rejected",


            "verification_id":

            result.id,


            "status":

            result.analyst_status

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )