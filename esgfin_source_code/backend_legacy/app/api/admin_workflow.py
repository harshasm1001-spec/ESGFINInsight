from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db


from app.services.admin_workflow_service import (

    create_approval,

    get_pending_reviews,

    update_approval

)



router = APIRouter(

    prefix="/admin-workflow",

    tags=["Admin Workflow"]

)




@router.post("/assign")

def assign_analyst_review(

    company_id:int,

    review_id:int,

    db:Session=Depends(get_db)

):

    try:

        result=create_approval(

            db,

            company_id,

            review_id

        )

        return {

            "message":"Review Assigned For Approval",

            "approval_id":result.id,

            "status":result.status

        }


    except Exception as e:

        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





@router.get("/pending")

def pending_reviews(

    db:Session=Depends(get_db)

):

    reviews=get_pending_reviews(db)


    return {

        "total":len(reviews),

        "reviews":[

            {

            "id":r.id,

            "company_id":r.company_id,

            "review_id":r.review_id,

            "status":r.status

            }

            for r in reviews

        ]

    }





@router.put("/{approval_id}")

def approve_reject(

    approval_id:int,

    status:str,

    comment:str,

    db:Session=Depends(get_db)

):

    try:

        approval=update_approval(

            db,

            approval_id,

            status,

            comment

        )


        return {

            "message":"Approval Updated",

            "status":approval.status

        }


    except Exception as e:

        raise HTTPException(

            status_code=400,

            detail=str(e)

        )