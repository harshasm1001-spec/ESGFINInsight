from sqlalchemy.orm import Session


from app.models.financial_ratios import FinancialRatio

from app.models.financial_scores import FinancialScore





# =====================================================
# NORMALIZATION
# =====================================================


def normalize_positive(

    value,

    minimum,

    maximum

):


    if maximum == minimum:

        return 0


    return (

        (value - minimum)

        /

        (maximum - minimum)

    ) * 100






# Debt Equity reverse scoring

def normalize_negative(

    value,

    minimum,

    maximum

):


    if maximum == minimum:

        return 0



    return (

        (maximum - value)

        /

        (maximum - minimum)

    ) * 100






# =====================================================
# FINANCIAL SCORE CALCULATION
# =====================================================


def calculate_financial_score(

    db: Session,

    company_id:int

):


    ratio = (

        db.query(FinancialRatio)

        .filter(

            FinancialRatio.company_id == company_id

        )

        .first()

    )



    if not ratio:


        raise Exception(

            "Financial ratios not found"

        )






    # =================================================
    # Benchmark values
    # These will later be replaced by all-company min max
    # =================================================


    CURRENT_RATIO_MIN = 0.63

    CURRENT_RATIO_MAX = 7.13



    CASH_RATIO_MIN = 0.05

    CASH_RATIO_MAX = 2.62



    NPM_MIN = 0

    NPM_MAX = 20



    ROA_MIN = 0

    ROA_MAX = 25



    DE_MIN = 0

    DE_MAX = 5



    ATR_MIN = 0

    ATR_MAX = 3






    # =================================================
    # Calculate scores
    # =================================================


    current_ratio_score = normalize_positive(

        ratio.current_ratio,

        CURRENT_RATIO_MIN,

        CURRENT_RATIO_MAX

    )



    cash_ratio_score = normalize_positive(

        ratio.cash_ratio,

        CASH_RATIO_MIN,

        CASH_RATIO_MAX

    )



    npm_score = normalize_positive(

        ratio.net_profit_margin,

        NPM_MIN,

        NPM_MAX

    )



    roa_score = normalize_positive(

        ratio.return_on_assets,

        ROA_MIN,

        ROA_MAX

    )



    debt_score = normalize_negative(

        ratio.debt_to_equity_ratio,

        DE_MIN,

        DE_MAX

    )



    asset_turnover_score = normalize_positive(

        ratio.asset_turnover_ratio,

        ATR_MIN,

        ATR_MAX

    )






    final_score = (

        current_ratio_score

        +

        cash_ratio_score

        +

        npm_score

        +

        roa_score

        +

        debt_score

        +

        asset_turnover_score

    ) / 6







    # =================================================
    # Save Financial Score
    # =================================================


    score = FinancialScore(


        company_id = company_id,


        current_ratio_score = current_ratio_score,


        cash_ratio_score = cash_ratio_score,


        net_profit_margin_score = npm_score,


        roa_score = roa_score,


        debt_to_equity_score = debt_score,


        asset_turnover_score = asset_turnover_score,


        financial_compliance_score = final_score


    )



    db.add(score)


    db.commit()


    db.refresh(score)



    return score