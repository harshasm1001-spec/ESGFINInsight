from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.viewer_service import (

    search_companies,

    get_company_ranking,

    compare_companies

)





router = APIRouter(

    prefix="/viewer",

    tags=["Viewer Workflow"]

)





# ---------------------------------------------------------
# Search Companies
# ---------------------------------------------------------

@router.get("/search/{keyword}")

def viewer_search(

    keyword:str,

    db:Session = Depends(get_db)

):


    try:


        companies = search_companies(

            db,

            keyword

        )


        return {


            "total":

            len(companies),



            "companies":

            [

                {


                    "id":company.id,

                    "name":company.name


                }

                for company in companies

            ]

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )







# ---------------------------------------------------------
# View Rankings
# ---------------------------------------------------------

@router.get("/rankings")

def viewer_rankings(

    db:Session = Depends(get_db)

):


    try:


        rankings = get_company_ranking(

            db

        )


        return {


            "total":

            len(rankings),



            "rankings":

            [

                {


                    "company_id":

                    r.company_id,


                    "score":

                    r.integrated_score,


                    "category":

                    r.performance_category


                }

                for r in rankings

            ]

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )








# ---------------------------------------------------------
# Compare Companies
# ---------------------------------------------------------

@router.get("/compare")

def compare(

    company_ids:list[int],

    db:Session = Depends(get_db)

):


    try:


        result = compare_companies(

            db,

            company_ids

        )


        return {


            "comparison":

            result


        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )