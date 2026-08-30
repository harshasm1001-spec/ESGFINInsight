from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session


from app.database.session import get_db


from app.services.ranking_service import (

    generate_company_rankings,

    generate_benchmark

)





router = APIRouter(

    prefix="/ranking",

    tags=["ESGFIN Ranking & Benchmarking"]

)





# ---------------------------------------------------------
# Company Rankings
# ---------------------------------------------------------

@router.get("/companies")
def get_company_rankings(

    db: Session = Depends(get_db)

):


    try:


        rankings = generate_company_rankings(

            db=db

        )


        return {


            "message":

            "Company Ranking Generated",


            "total_companies":

            len(rankings),


            "rankings":

            rankings


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )






# ---------------------------------------------------------
# Industry Benchmark
# ---------------------------------------------------------

@router.get("/benchmark")
def get_industry_benchmark(

    db: Session = Depends(get_db)

):


    try:


        benchmark = generate_benchmark(

            db=db

        )


        return {


            "message":

            "Industry Benchmark Generated",


            "benchmark":

            benchmark


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )