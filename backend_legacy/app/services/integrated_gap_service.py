from sqlalchemy.orm import Session


from app.models.esg_gap_analysis import ESGGapAnalysis

from app.models.financial_gap_analysis import FinancialGapAnalysis





def generate_integrated_gaps(

    db: Session,

    company_id: int,

    document_id: int

):


    integrated_gaps = []



    # -----------------------------------
    # ESG Gap Analysis
    # -----------------------------------


    esg_gaps = (

        db.query(ESGGapAnalysis)

        .filter(

            ESGGapAnalysis.document_id == document_id

        )

        .all()

    )



    for gap in esg_gaps:


        integrated_gaps.append(


            {


                "source":

                "ESG",


                "category":

                "Sustainability",


                "status":

                gap.status,


                "description":

                gap.gap_description,


                "recommendation":

                gap.recommendation,


                "priority":

                "High"

            }


        )







    # -----------------------------------
    # Financial Gap Analysis
    # -----------------------------------


    financial_gaps = (

        db.query(FinancialGapAnalysis)

        .filter(

            FinancialGapAnalysis.company_id == company_id

        )

        .all()

    )



    for gap in financial_gaps:


        integrated_gaps.append(


            {


                "source":

                "Financial",


                "category":

                "Financial Stability",


                "status":

                gap.status,


                "description":

                gap.gap_description,


                "recommendation":

                gap.recommendation,


                "priority":

                "Medium"

            }


        )





    return integrated_gaps