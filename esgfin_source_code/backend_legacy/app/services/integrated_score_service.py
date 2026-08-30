from sqlalchemy.orm import Session

from app.models.esg_scores import ESGScore
from app.models.financial_scores import FinancialScore
from app.models.integrated_assessment import IntegratedAssessment



def classify_performance(score):


    if score >= 90:

        return "Excellent"


    elif score >= 80:

        return "Very Good"


    elif score >= 70:

        return "Good"


    elif score >= 60:

        return "Satisfactory"


    elif score >= 50:

        return "Needs Improvement"


    else:

        return "Poor"





def generate_integrated_score(

    db: Session,

    company_id: int,

    document_id: int

):


    # ESG Score

    esg = (

        db.query(ESGScore)

        .filter(

            ESGScore.document_id == document_id

        )

        .first()

    )


    if not esg:

        raise Exception(

            "ESG score not found"

        )




    # Financial Score

    financial = (

        db.query(FinancialScore)

        .filter(

            FinancialScore.document_id == company_id

        )

        .first()

    )


    if not financial:

        raise Exception(

            "Financial score not found"

        )




    integrated_score = (

        esg.final_esg_score

        +

        financial.financial_compliance_score

    ) / 2




    category = classify_performance(

        integrated_score

    )




    assessment = IntegratedAssessment(


        company_id=company_id,


        document_id=document_id,


        esg_score=esg.final_esg_score,


        financial_score=financial.financial_compliance_score,


        integrated_score=round(

            integrated_score,

            2

        ),


        performance_category=category

    )



    db.add(assessment)

    db.commit()

    db.refresh(assessment)



    return assessment