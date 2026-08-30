from sqlalchemy.orm import Session


from app.models.integrated_assessment import IntegratedAssessment

from app.models.integrated_recommendations import IntegratedRecommendation


from app.services.ranking_service import (
    generate_company_rankings,
    generate_benchmark
)


from app.services.integrated_gap_service import (
    generate_integrated_gaps
)





def generate_integrated_report(

    db: Session,

    company_id: int,

    document_id: int

):


    # ---------------------------------
    # Integrated Assessment
    # ---------------------------------

    assessment = (

        db.query(IntegratedAssessment)

        .filter(

            IntegratedAssessment.company_id == company_id

        )

        .order_by(

            IntegratedAssessment.id.desc()

        )

        .first()

    )



    if not assessment:


        raise Exception(

            "Integrated assessment not found"

        )





    # ---------------------------------
    # Ranking
    # ---------------------------------

    rankings = generate_company_rankings(

        db

    )


    company_rank = None



    for item in rankings:


        if item["company_id"] == company_id:


            company_rank = item

            break






    # ---------------------------------
    # Benchmark
    # ---------------------------------

    benchmark = generate_benchmark(

        db

    )






    # ---------------------------------
    # Integrated Gaps
    # ---------------------------------

    gaps = generate_integrated_gaps(

        db=db,

        company_id=company_id,

        document_id=document_id

    )






    # ---------------------------------
    # Recommendations
    # ---------------------------------

    recommendations = (

        db.query(IntegratedRecommendation)

        .filter(

            IntegratedRecommendation.company_id == company_id

        )

        .all()

    )







    return {


        "company_id":

        company_id,


        "esg_score":

        assessment.esg_score,


        "financial_score":

        assessment.financial_score,


        "integrated_esgfin_score":

        assessment.integrated_score,


        "performance_category":

        assessment.performance_category,



        "ranking":

        company_rank,



        "benchmark":

        benchmark,



        "gaps":

        gaps,



        "recommendations":

        [

            {


                "category":

                r.category,


                "priority":

                r.priority,


                "recommendation":

                r.recommendation


            }


            for r in recommendations

        ]

    }