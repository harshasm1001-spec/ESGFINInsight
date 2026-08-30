from sqlalchemy.orm import Session

from app.models.admin_approval import AdminApproval




def create_approval(

    db: Session,

    company_id:int,

    review_id:int

):


    approval = AdminApproval(

        company_id=company_id,

        review_id=review_id,

        status="Pending"

    )


    db.add(approval)

    db.commit()

    db.refresh(approval)


    return approval





def get_pending_reviews(

    db:Session

):


    return (

        db.query(AdminApproval)

        .filter(

            AdminApproval.status=="Pending"

        )

        .all()

    )






def update_approval(

    db:Session,

    approval_id:int,

    status:str,

    comment:str

):


    approval=(

        db.query(AdminApproval)

        .filter(

            AdminApproval.id==approval_id

        )

        .first()

    )


    if not approval:

        raise Exception(
            "Approval not found"
        )


    approval.status=status

    approval.admin_comment=comment


    db.commit()

    db.refresh(approval)


    return approval