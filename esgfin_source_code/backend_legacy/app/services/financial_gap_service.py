from sqlalchemy.orm import Session


from app.models.financial_scores import FinancialScore

from app.models.financial_ratios import FinancialRatio

from app.models.financial_gap_analysis import FinancialGapAnalysis





# ---------------------------------------------------------
# Financial Gap Rules
# ---------------------------------------------------------

def get_gap_details(

    ratio_name,

    score,

    value

):


    if score >= 80:


        return {

            "status": "Strong",

            "gap":

            "No significant financial weakness identified",

            "recommendation":

            "Maintain current financial performance"

        }



    elif score >= 60:


        return {

            "status": "Moderate",

            "gap":

            f"{ratio_name} requires monitoring",

            "recommendation":

            f"Improve {ratio_name} performance gradually"

        }



    else:


        rules = {


            "Current Ratio":

            (

                "Weak liquidity position",

                "Improve current asset management and maintain adequate working capital"

            ),


            "Cash Ratio":

            (

                "Low immediate cash availability",

                "Improve cash reserves and short-term liquidity"

            ),


            "Net Profit Margin":

            (

                "Low profitability efficiency",

                "Control operating costs and improve revenue efficiency"

            ),


            "Return on Assets":

            (

                "Assets are not generating sufficient returns",

                "Improve asset utilisation and operational efficiency"

            ),


            "Debt to Equity Ratio":

            (

                "High financial leverage risk",

                "Reduce dependency on external borrowings and strengthen equity base"

            ),


            "Asset Turnover Ratio":

            (

                "Low asset utilisation",

                "Improve sales generation from available assets"

            )

        }



        gap, recommendation = rules.get(

            ratio_name,

            (

                "Financial weakness identified",

                "Improve financial performance"

            )

        )



        return {


            "status":

            "Needs Improvement",


            "gap":

            gap,


            "recommendation":

            recommendation

        }





# ---------------------------------------------------------
# Generate Financial Gap Analysis
# ---------------------------------------------------------

def generate_financial_gap_analysis(

    db: Session,

    company_id: int

):


    score = (

        db.query(FinancialScore)

        .filter(

            FinancialScore.document_id == company_id

        )

        .first()

    )



    ratio = (

        db.query(FinancialRatio)

        .filter(

            FinancialRatio.document_id == company_id

        )

        .first()

    )



    if not score or not ratio:


        raise Exception(

            "Financial score or ratio data not found"

        )




    financial_metrics = [


        (

            "Current Ratio",

            ratio.current_ratio,

            score.current_ratio_score

        ),


        (

            "Cash Ratio",

            ratio.cash_ratio,

            score.cash_ratio_score

        ),


        (

            "Net Profit Margin",

            ratio.net_profit_margin,

            score.net_profit_margin_score

        ),


        (

            "Return on Assets",

            ratio.return_on_assets,

            score.roa_score

        ),


        (

            "Debt to Equity Ratio",

            ratio.debt_to_equity_ratio,

            score.debt_to_equity_score

        ),


        (

            "Asset Turnover Ratio",

            ratio.asset_turnover_ratio,

            score.asset_turnover_score

        )

    ]



    results = []



    for name, value, metric_score in financial_metrics:



        details = get_gap_details(

            name,

            metric_score,

            value

        )



        gap = FinancialGapAnalysis(


            company_id=company_id,


            ratio_name=name,


            ratio_value=value,


            score=metric_score,


            status=details["status"],


            gap_description=details["gap"],


            recommendation=details["recommendation"]

        )



        db.add(gap)

        results.append(gap)



    db.commit()



    return results