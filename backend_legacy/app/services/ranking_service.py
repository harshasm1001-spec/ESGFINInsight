from sqlalchemy.orm import Session

from sqlalchemy import desc, func

from app.models.integrated_assessment import IntegratedAssessment





def generate_company_rankings(

    db: Session

):


    assessments = (

        db.query(IntegratedAssessment)

        .order_by(

            desc(

                IntegratedAssessment.integrated_score

            )

        )

        .all()

    )



    rankings = []



    rank = 1



    for assessment in assessments:


        rankings.append(


            {


                "rank": rank,


                "company_id":

                assessment.company_id,


                "document_id":

                assessment.document_id,


                "esg_score":

                assessment.esg_score,


                "financial_score":

                assessment.financial_score,


                "integrated_score":

                assessment.integrated_score,


                "performance_category":

                assessment.performance_category


            }


        )


        rank += 1



    return rankings





def generate_benchmark(

    db: Session

):


    average_score = (

        db.query(

            func.avg(

                IntegratedAssessment.integrated_score

            )

        )

        .scalar()

    )



    if average_score is None:

        return {


            "industry_average":0

        }



    return {


        "industry_average":

        round(

            average_score,

            2

        )

    }