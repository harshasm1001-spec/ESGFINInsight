from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException
)

from sqlalchemy.orm import Session

import os
import shutil


from app.database.session import get_db


from app.models.financial_documents import FinancialDocument


from app.services.financial_excel_service import (
    extract_company_financial_data
)


from app.services.financial_ratio_service import (
    calculate_financial_ratios
)


from app.services.financial_score_service import (
    calculate_financial_score
)


from app.services.financial_gap_service import (
    generate_financial_gap_analysis
)


from app.services.financial_recommendation_service import (
    generate_financial_recommendations
)





router = APIRouter(

    prefix="/financial-analysis",

    tags=["AI Financial Compliance Engine"]

)



UPLOAD_FOLDER = "uploads/financial"


os.makedirs(

    UPLOAD_FOLDER,

    exist_ok=True

)





# ---------------------------------------------------------
# Upload Financial Excel
# ---------------------------------------------------------

@router.post("/upload")
def upload_financial_file(


    company_id: int,


    document_id: int,


    document_type: str,


    file: UploadFile = File(...),


    db: Session = Depends(get_db)

):


    allowed_types = [

        "FINANCIAL_INCOME",

        "FINANCIAL_BALANCE"

    ]



    if document_type not in allowed_types:


        raise HTTPException(

            status_code=400,

            detail="Invalid financial document type"

        )



    extension = os.path.splitext(

        file.filename

    )[1].lower()



    if extension not in [".xlsx", ".xls"]:


        raise HTTPException(

            status_code=400,

            detail="Only Excel files allowed"

        )



    file_path = os.path.join(

        UPLOAD_FOLDER,

        file.filename

    )



    with open(

        file_path,

        "wb"

    ) as buffer:


        shutil.copyfileobj(

            file.file,

            buffer

        )



    financial_document = FinancialDocument(


        company_id=company_id,


        document_id=document_id,


        file_name=file.filename,


        file_type=extension,


        document_type=document_type,


        status="Uploaded"

    )



    db.add(financial_document)

    db.commit()

    db.refresh(financial_document)



    return {


        "message":

        "Financial Excel Uploaded Successfully",


        "company_id":

        company_id,


        "document_type":

        document_type,


        "file":

        file.filename,


        "status":

        "Waiting for Financial Analysis"

    }





# ---------------------------------------------------------
# Start Financial Extraction
# ---------------------------------------------------------

@router.post("/{company_id}/start")
def start_financial_analysis(


    company_id: int,


    db: Session = Depends(get_db)

):


    try:


        extracted_records = extract_company_financial_data(

            db=db,

            company_id=company_id

        )



        return {


            "message":

            "Financial Extraction Completed",



            "company_id":

            company_id,



            "records_extracted":

            len(extracted_records)

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





# ---------------------------------------------------------
# Calculate Financial Ratios
# ---------------------------------------------------------

@router.post("/{company_id}/calculate-ratios")
def calculate_ratios(


    company_id: int,


    db: Session = Depends(get_db)

):


    try:


        ratio = calculate_financial_ratios(

            db=db,

            company_id=company_id

        )



        return {


            "message":

            "Financial Ratios Calculated Successfully",



            "company_id":

            company_id,



            "current_ratio":

            ratio.current_ratio,



            "cash_ratio":

            ratio.cash_ratio,



            "net_profit_margin":

            ratio.net_profit_margin,



            "return_on_assets":

            ratio.return_on_assets,



            "debt_to_equity_ratio":

            ratio.debt_to_equity_ratio,



            "asset_turnover_ratio":

            ratio.asset_turnover_ratio

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





# ---------------------------------------------------------
# Calculate Financial Compliance Score
# ---------------------------------------------------------

@router.post("/{company_id}/calculate-score")
def calculate_score(


    company_id: int,


    db: Session = Depends(get_db)

):


    try:


        score = calculate_financial_score(

            db=db,

            company_id=company_id

        )



        return {


            "message":

            "Financial Compliance Score Generated",



            "company_id":

            company_id,



            "current_ratio_score":

            score.current_ratio_score,



            "cash_ratio_score":

            score.cash_ratio_score,



            "net_profit_margin_score":

            score.net_profit_margin_score,



            "roa_score":

            score.roa_score,



            "debt_to_equity_score":

            score.debt_to_equity_score,



            "asset_turnover_score":

            score.asset_turnover_score,



            "financial_compliance_score":

            score.financial_compliance_score

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





# ---------------------------------------------------------
# Generate Financial Gap Analysis
# ---------------------------------------------------------

@router.post("/{company_id}/generate-gaps")
def generate_financial_gaps(


    company_id: int,


    db: Session = Depends(get_db)

):


    try:


        gaps = generate_financial_gap_analysis(

            db=db,

            company_id=company_id

        )



        return {


            "message":

            "Financial Gap Analysis Generated",



            "company_id":

            company_id,



            "total_gaps":

            len(gaps),



            "gaps": [


                {


                    "ratio_name":

                    gap.ratio_name,


                    "ratio_value":

                    gap.ratio_value,


                    "score":

                    gap.score,


                    "status":

                    gap.status,


                    "gap_description":

                    gap.gap_description,


                    "recommendation":

                    gap.recommendation


                }


                for gap in gaps

            ]

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )





# ---------------------------------------------------------
# Generate Financial Recommendations
# ---------------------------------------------------------

@router.post("/{company_id}/generate-recommendations")
def generate_recommendations(


    company_id: int,


    db: Session = Depends(get_db)

):


    try:


        recommendations = generate_financial_recommendations(

            db=db,

            company_id=company_id

        )



        return {


            "message":

            "Financial Recommendations Generated",



            "company_id":

            company_id,



            "total_recommendations":

            len(recommendations),



            "recommendations": [


                {


                    "type":

                    item.recommendation_type,


                    "priority":

                    item.priority,


                    "recommendation":

                    item.recommendation_text


                }


                for item in recommendations

            ]

        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )