from sqlalchemy.orm import Session

from app.models.document_analysis import DocumentAnalysis
from app.models.esg_qualitative_analysis import ESGQualitativeAnalysis
from app.models.esg_variable import ESGVariable

from app.ai_engine.qualitative_analyzer import (
    detect_esg_evidence,
    analyze_sentiment,
)



def process_qualitative_analysis(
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



    evidence_results = detect_esg_evidence(

        analysis.extracted_text

    )



    saved_results = []



    for result in evidence_results:



        variable = (

            db.query(ESGVariable)

            .filter(
                ESGVariable.code
                ==
                result["variable_code"]
            )

            .first()

        )



        record = ESGQualitativeAnalysis(

            document_id=document_id,

            variable_id=(
                variable.id
                if variable
                else None
            ),

            category=(
                result["variable_code"]
            ),

            detected_keyword=result["keyword"],

            evidence_text=result["evidence"],

            sentiment=(
                analyze_sentiment(
                    result["evidence"]
                )
            ),

            confidence_score=result["confidence"]

        )



        db.add(record)

        saved_results.append(record)



    db.commit()



    return saved_results