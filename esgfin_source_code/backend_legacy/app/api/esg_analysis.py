from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database.session import get_db


from app.services.document_analysis_service import (
    process_document_analysis
)

from app.services.esg_fusion_service import (
    generate_esg_score
)

from app.services.esg_gap_service import (
    generate_gap_analysis
)

from app.services.esg_recommendation_service import (
    generate_recommendations
)


from app.models.document import Document



router = APIRouter(

    prefix="/esg-analysis",

    tags=["AI ESG Assessment Engine"]

)



# ---------------------------------------------------------
# Start ESG Analysis
# ---------------------------------------------------------

@router.post("/{document_id}/start")
def start_esg_analysis(

    document_id: int,

    db: Session = Depends(get_db)

):


    # --------------------------------
    # Check Document Exists
    # --------------------------------

    document = (

        db.query(Document)

        .filter(
            Document.id == document_id
        )

        .first()

    )


    if document is None:

        raise HTTPException(

            status_code=404,

            detail="Document not found"

        )



    # --------------------------------
    # AI Document Intelligence Engine
    # --------------------------------

    result = process_document_analysis(

        db=db,

        document_id=document_id

    )



    # --------------------------------
    # ESG Fusion Scoring Engine
    # Qualitative + Quantitative
    # --------------------------------

    esg_score = generate_esg_score(

        db=db,

        document_id=document_id

    )



    # --------------------------------
    # ESG Gap Analysis Engine
    # --------------------------------

    gap_results = generate_gap_analysis(

        db=db,

        document_id=document_id

    )



    total_gaps = sum(

        1

        for gap in gap_results

        if gap.status == "Missing"

    )



    # --------------------------------
    # ESG Recommendation Engine
    # --------------------------------

    recommendation_results = generate_recommendations(

        db=db,

        document_id=document_id

    )



    # --------------------------------
    # Final ESG Assessment Response
    # --------------------------------

    return {


        "message":

        "AI ESG Analysis Completed",



        "document_id":

        document_id,



        "pages":

        result.total_pages,



        "status":

        result.processing_status,



        # ESG Fusion Score

        "esg_score_generated":

        True,



        "environmental_score":

        esg_score.environmental_score,



        "social_score":

        esg_score.social_score,



        "governance_score":

        esg_score.governance_score,



        "final_esg_score":

        esg_score.final_esg_score,



        # Gap Analysis

        "gap_analysis_generated":

        True,



        "total_gaps":

        total_gaps,



        # Recommendations

        "recommendations_generated":

        True,



        "total_recommendations":

        len(recommendation_results)

    }