from sqlalchemy.orm import Session

from app.models.financial_extracted_data import FinancialExtractedData
from app.models.financial_ratios import FinancialRatio



# =====================================================
# GET COMPANY FINANCIAL DATA
# =====================================================

def get_company_data(
    db: Session,
    company_id: int
):

    data = (
        db.query(FinancialExtractedData)
        .filter(
            FinancialExtractedData.company_id == company_id
        )
        .all()
    )


    if not data:

        raise Exception(
            "Financial extracted data not found for company"
        )


    return data





# =====================================================
# GET METRIC VALUE
# =====================================================

def get_metric_value(
    data,
    metric_name
):

    for item in data:

        if item.metric_name == metric_name:

            return float(item.extracted_value)


    return 0





# =====================================================
# CALCULATE FINANCIAL RATIOS
# =====================================================

def calculate_financial_ratios(

    db: Session,

    company_id: int

):


    extracted_data = get_company_data(

        db,

        company_id

    )



    print(
        "COMPANY FINANCIAL DATA:",
        [
            (
                item.metric_name,
                item.extracted_value
            )

            for item in extracted_data
        ]
    )





    revenue = get_metric_value(
        extracted_data,
        "Revenue"
    )


    pat = get_metric_value(
        extracted_data,
        "Profit After Tax"
    )


    total_assets = get_metric_value(
        extracted_data,
        "Total Assets"
    )


    current_assets = get_metric_value(
        extracted_data,
        "Current Assets"
    )


    current_liabilities = get_metric_value(
        extracted_data,
        "Current Liabilities"
    )


    cash = get_metric_value(
        extracted_data,
        "Cash & Bank Balance"
    )


    liabilities = get_metric_value(
        extracted_data,
        "Total Liabilities"
    )


    equity = get_metric_value(
        extracted_data,
        "Equity"
    )





    # =====================================================
    # VALIDATION
    # =====================================================


    missing = []


    required = {

        "Revenue": revenue,

        "Profit After Tax": pat,

        "Total Assets": total_assets,

        "Current Assets": current_assets,

        "Current Liabilities": current_liabilities,

        "Cash & Bank Balance": cash,

        "Total Liabilities": liabilities,

        "Equity": equity

    }



    for key,value in required.items():

        if value == 0:

            missing.append(key)



    if missing:

        raise Exception(

            f"Missing financial variables: {missing}"

        )





    # =====================================================
    # RATIO CALCULATIONS
    # =====================================================


    current_ratio = (

        current_assets /

        current_liabilities

    )


    cash_ratio = (

        cash /

        current_liabilities

    )


    net_profit_margin = (

        pat /

        revenue

    ) * 100



    return_on_assets = (

        pat /

        total_assets

    ) * 100



    debt_to_equity_ratio = (

        liabilities /

        equity

    )



    asset_turnover_ratio = (

        revenue /

        total_assets

    )






    # =====================================================
    # REMOVE OLD RATIO RECORD
    # (avoid duplicate calculation)
    # =====================================================


    db.query(FinancialRatio).filter(

        FinancialRatio.company_id == company_id

    ).delete()



    db.commit()






    # =====================================================
    # SAVE COMPANY LEVEL RATIO
    # =====================================================


    ratio = FinancialRatio(

        company_id=company_id,

        current_ratio=current_ratio,

        cash_ratio=cash_ratio,

        net_profit_margin=net_profit_margin,

        return_on_assets=return_on_assets,

        debt_to_equity_ratio=debt_to_equity_ratio,

        asset_turnover_ratio=asset_turnover_ratio

    )



    db.add(ratio)


    db.commit()


    db.refresh(ratio)



    print(
        "FINANCIAL RATIOS SAVED FOR COMPANY:",
        company_id
    )



    return ratio