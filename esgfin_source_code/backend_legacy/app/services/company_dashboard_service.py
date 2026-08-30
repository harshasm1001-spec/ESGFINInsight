from sqlalchemy.orm import Session


from app.models.esg_scores import ESGScore

from app.models.financial_scores import FinancialScore

from app.models.integrated_assessment import IntegratedAssessment

from app.models.integrated_recommendations import IntegratedRecommendation





def get_company_dashboard(

    db: Session,

    company_id:int

):


    esg = (

        db.query(ESGScore)

        .filter(

            ESGScore.company_id == company_id

        )

        .order_by(

            ESGScore.id.desc()

        )

        .first()

    )





    financial = (

        db.query(FinancialScore)

        .filter(

            FinancialScore.company_id == company_id

        )

        .order_by(

            FinancialScore.id.desc()

        )

        .first()

    )





    integrated = (

        db.query(IntegratedAssessment)

        .filter(

            IntegratedAssessment.company_id == company_id

        )

        .order_by(

            IntegratedAssessment.id.desc()

        )

        .first()

    )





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



        "ESG_Assessment":

        {


            "score":

            esg.final_esg_score

            if esg else None


        },



        "Financial_Assessment":

        {


            "score":

            financial.financial_compliance_score

            if financial else None


        },



        "Integrated_Assessment":

        {


            "score":

            integrated.integrated_score

            if integrated else None,


            "category":

            integrated.performance_category

            if integrated else None


        },



        "AI_Recommendations":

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