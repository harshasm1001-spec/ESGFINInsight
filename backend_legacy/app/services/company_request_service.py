from sqlalchemy.orm import Session


from app.models.company_request import CompanyRequest





# ---------------------------------------------------------
# Create Company Change Request
# ---------------------------------------------------------

def create_company_request(

    db: Session,

    company_id: int,

    request_type: str,

    description: str

):


    request = CompanyRequest(

        company_id=company_id,

        request_type=request_type,

        description=description,

        status="Pending"

    )


    db.add(request)

    db.commit()

    db.refresh(request)


    return request







# ---------------------------------------------------------
# Get Company Requests
# ---------------------------------------------------------

def get_company_requests(

    db: Session,

    company_id: int

):


    requests = (

        db.query(CompanyRequest)

        .filter(

            CompanyRequest.company_id == company_id

        )

        .all()

    )


    return requests