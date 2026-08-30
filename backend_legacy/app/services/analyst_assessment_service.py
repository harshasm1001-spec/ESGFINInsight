from sqlalchemy.orm import Session


from app.models.esg_scores import ESGScore

from app.models.financial_scores import FinancialScore

from app.models.integrated_assessment import IntegratedAssessment





def get_company_assessment_summary(

    db: Session,

    company_id: int

):


    esg_score = (

        db.query(ESGScore)

        .filter(

            ESGScore.company_id == company_id

        )

        .order_by(

            ESGScore.id.desc()

        )

        .first()

    )




    financial_score = (

        db.query(FinancialScore)

        .filter(

            FinancialScore.company_id == company_id

        )

        .order_by(

            FinancialScore.id.desc()

        )

        .first()

    )





    integrated_score = (

        db.query(IntegratedAssessment)

        .filter(

            IntegratedAssessment.company_id == company_id

        )

        .order_by(

            IntegratedAssessment.id.desc()

        )

        .first()

    )





    return {


        "company_id":

        company_id,



        "esg_assessment":

        {


            "score":

            esg_score.final_esg_score

            if esg_score else None


        },



        "financial_assessment":

        {


            "score":

            financial_score.financial_compliance_score

            if financial_score else None


        },



        "integrated_assessment":

        {


            "score":

            integrated_score.integrated_score

            if integrated_score else None,


            "category":

            integrated_score.performance_category

            if integrated_score else None


        }

    }