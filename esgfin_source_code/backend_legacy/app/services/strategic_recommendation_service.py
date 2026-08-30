from sqlalchemy.orm import Session


from app.models.integrated_assessment import IntegratedAssessment

from app.models.integrated_recommendations import IntegratedRecommendation





def generate_strategic_recommendations(

    db: Session,

    company_id: int

):


    # Get Integrated Assessment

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





    recommendations = []





    # --------------------------------
    # ESG Recommendation Logic
    # --------------------------------


    if assessment.esg_score < 70:


        recommendations.append(

            {

                "category":

                "ESG Sustainability",


                "priority":

                "High",


                "recommendation":

                "Improve ESG readiness by strengthening environmental management, social responsibility and governance practices."

            }

        )


    else:


        recommendations.append(

            {


                "category":

                "ESG Sustainability",


                "priority":

                "Low",


                "recommendation":

                "Maintain strong ESG practices and continue sustainability improvements."

            }

        )








    # --------------------------------
    # Financial Recommendation Logic
    # --------------------------------


    if assessment.financial_score < 70:


        recommendations.append(

            {


                "category":

                "Financial Compliance",


                "priority":

                "High",


                "recommendation":

                "Improve financial compliance by strengthening liquidity, profitability and financial risk management."

            }

        )


    else:


        recommendations.append(

            {


                "category":

                "Financial Compliance",


                "priority":

                "Low",


                "recommendation":

                "Maintain financial discipline and optimize existing financial performance."

            }

        )







    saved_recommendations = []





    for item in recommendations:


        recommendation = IntegratedRecommendation(


            company_id=company_id,


            category=item["category"],


            priority=item["priority"],


            recommendation=item["recommendation"]


        )


        db.add(recommendation)


        saved_recommendations.append(

            recommendation

        )





    db.commit()





    for item in saved_recommendations:

        db.refresh(item)





    return saved_recommendations