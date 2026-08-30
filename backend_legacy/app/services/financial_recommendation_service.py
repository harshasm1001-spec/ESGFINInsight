from sqlalchemy.orm import Session


from app.models.financial_gap_analysis import (
    FinancialGapAnalysis
)


from app.models.financial_recommendation import (
    FinancialRecommendation
)





# ---------------------------------------------------------
# Recommendation Rules
# ---------------------------------------------------------

def generate_recommendation_details(

    ratio_name,

    status

):


    recommendations = {


        "Current Ratio":

        {

            "type":

            "Liquidity Management",

            "priority":

            "High",

            "text":

            "Improve working capital management by maintaining adequate current assets to meet short-term obligations."

        },


        "Cash Ratio":

        {

            "type":

            "Cash Management",

            "priority":

            "High",

            "text":

            "Strengthen cash reserves and improve short-term liquidity position."

        },


        "Net Profit Margin":

        {

            "type":

            "Profitability Improvement",

            "priority":

            "Medium",

            "text":

            "Improve profitability by controlling operating expenses and increasing operational efficiency."

        },


        "Return on Assets":

        {

            "type":

            "Asset Utilisation",

            "priority":

            "Medium",

            "text":

            "Improve utilisation of assets to generate better returns."

        },


        "Debt to Equity Ratio":

        {

            "type":

            "Capital Structure",

            "priority":

            "High",

            "text":

            "Reduce dependency on external borrowings and strengthen equity base."

        },


        "Asset Turnover Ratio":

        {

            "type":

            "Operational Efficiency",

            "priority":

            "Medium",

            "text":

            "Increase revenue generation from available assets."

        }

    }



    return recommendations.get(

        ratio_name

    )





# ---------------------------------------------------------
# Generate Financial Recommendations
# ---------------------------------------------------------

def generate_financial_recommendations(

    db: Session,

    company_id: int

):


    gaps = (

        db.query(FinancialGapAnalysis)

        .filter(

            FinancialGapAnalysis.company_id == company_id

        )

        .all()

    )



    if not gaps:


        raise Exception(

            "Financial gaps not found"

        )



    results = []



    for gap in gaps:



        # Generate only for weak areas

        if gap.status == "Strong":

            continue



        details = generate_recommendation_details(

            gap.ratio_name,

            gap.status

        )



        if details is None:

            continue



        recommendation = FinancialRecommendation(


            company_id=company_id,


            gap_id=gap.id,


            recommendation_type=

            details["type"],


            recommendation_text=

            details["text"],


            priority=

            details["priority"]

        )



        db.add(recommendation)

        results.append(recommendation)



    db.commit()



    return results