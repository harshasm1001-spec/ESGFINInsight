from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.company_request_service import (

    create_company_request,

    get_company_requests

)




router = APIRouter(

    prefix="/company",

    tags=["Company Requests"]

)





@router.post("/request-change")

def request_change(

    company_id:int,

    request_type:str,

    description:str,

    db:Session = Depends(get_db)

):


    try:


        result = create_company_request(

            db,

            company_id,

            request_type,

            description

        )


        return {


            "message":

            "Change Request Submitted Successfully",


            "request_id":

            result.id,


            "status":

            result.status


        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )







@router.get("/{company_id}/requests")

def view_requests(

    company_id:int,

    db:Session = Depends(get_db)

):


    requests = get_company_requests(

        db,

        company_id

    )


    return {


        "total":

        len(requests),



        "requests":

        [

            {


                "id":r.id,

                "type":r.request_type,

                "description":r.description,

                "status":r.status


            }


            for r in requests

        ]

    }