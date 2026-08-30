from sqlalchemy.orm import Session


from app.models.esg_scores import ESGScore

from app.models.financial_scores import FinancialScore

from app.models.integrated_assessment import IntegratedAssessment





def get_dashboard_charts(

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





    return {


        "labels":

        [

            "ESG Score",

            "Financial Compliance",

            "ESGFIN Score"

        ],



        "values":

        [

            esg.final_esg_score

            if esg else 0,



            financial.financial_compliance_score

            if financial else 0,



            integrated.integrated_score

            if integrated else 0

        ]

    }