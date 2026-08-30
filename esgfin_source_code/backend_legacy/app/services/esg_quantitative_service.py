from sqlalchemy.orm import Session

from app.models.document_analysis import DocumentAnalysis
from app.models.esg_quantitative_analysis import ESGQuantitativeAnalysis

from app.ai_engine.quantitative_analyzer import (
    analyze_quantitative_data
)



def process_quantitative_analysis(
    db: Session,
    document_id: int
):


    analysis = (

        db.query(DocumentAnalysis)

        .filter(
            DocumentAnalysis.document_id == document_id
        )

        .first()

    )


    if analysis is None:

        raise Exception(
            "Document analysis not found"
        )



    extracted_results = analyze_quantitative_data(

        analysis.extracted_text

    )



    saved_results = []



    for result in extracted_results:


        record = ESGQuantitativeAnalysis(

            document_id=document_id,

            metric_name=result["metric_name"],

            extracted_value=result["value"],

            unit=result["unit"],

            evidence_text=result["evidence"],

            confidence_score=result["confidence"]

        )


        db.add(record)

        saved_results.append(record)



    db.commit()



    return saved_results