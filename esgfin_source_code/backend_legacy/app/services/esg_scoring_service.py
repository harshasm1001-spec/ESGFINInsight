from sqlalchemy.orm import Session

from app.models.esg_qualitative_analysis import (
    ESGQualitativeAnalysis
)

from app.models.esg_quantitative_analysis import (
    ESGQuantitativeAnalysis
)

from app.models.esg_scores import (
    ESGScore
)


def calculate_esg_score(
    db: Session,
    document_id: int
):


    # ==========================================
    # 1. QUALITATIVE ANALYSIS
    # ==========================================


    qualitative_records = (
        db.query(ESGQualitativeAnalysis)
        .filter(
            ESGQualitativeAnalysis.document_id == document_id
        )
        .all()
    )


    if not qualitative_records:

        raise Exception(
            "No qualitative ESG evidence found"
        )



    detected_variables = set()


    for record in qualitative_records:

        if record.category:

            detected_variables.add(
                record.category
            )



    # ==========================================
    # ESG PILLARS
    # ==========================================


    environmental = [
        "E1","E2","E3","E4","E5"
    ]


    social = [
        "S1","S2","S3","S4","S5"
    ]


    governance = [
        "G1","G2","G3","G4","G5","G6","G7"
    ]



    e_score = (
        len(set(environmental) & detected_variables)
        / 5
    ) * 100



    s_score = (
        len(set(social) & detected_variables)
        / 5
    ) * 100



    g_score = (
        len(set(governance) & detected_variables)
        / 7
    ) * 100



    qualitative_esg_score = (
        e_score+s_score+g_score
    ) / 3



    # ==========================================
    # 2. QUANTITATIVE ANALYSIS
    # ==========================================


    quantitative_records = (
        db.query(ESGQuantitativeAnalysis)
        .filter(
            ESGQuantitativeAnalysis.document_id == document_id
        )
        .all()
    )



    if quantitative_records:


        confidence_scores=[]


        for item in quantitative_records:


            score = item.confidence_score or 0


            if score <= 1:

                score = score * 100


            confidence_scores.append(score)



        quantitative_esg_score = (
            sum(confidence_scores)
            /
            len(confidence_scores)
        )


    else:


        quantitative_esg_score = 0




    # ==========================================
    # 3. FINAL ESG FUSION
    # ==========================================


    final_esg_score = (

        qualitative_esg_score

        +

        quantitative_esg_score

    ) / 2




    # ==========================================
    # 4. SAVE / UPDATE SCORE
    # ==========================================


    existing = (

        db.query(ESGScore)

        .filter(
            ESGScore.document_id == document_id
        )

        .order_by(
            ESGScore.id.desc()
        )

        .first()

    )



    if existing:


        existing.qualitative_esg_score = round(
            qualitative_esg_score,
            2
        )


        existing.quantitative_esg_score = round(
            quantitative_esg_score,
            2
        )


        existing.environmental_score = round(
            e_score,
            2
        )


        existing.social_score = round(
            s_score,
            2
        )


        existing.governance_score = round(
            g_score,
            2
        )


        existing.final_esg_score = round(
            final_esg_score,
            2
        )


        db.commit()

        db.refresh(existing)


        return existing




    new_score = ESGScore(


        document_id=document_id,


        qualitative_esg_score=round(
            qualitative_esg_score,
            2
        ),


        quantitative_esg_score=round(
            quantitative_esg_score,
            2
        ),


        environmental_score=round(
            e_score,
            2
        ),


        social_score=round(
            s_score,
            2
        ),


        governance_score=round(
            g_score,
            2
        ),


        final_esg_score=round(
            final_esg_score,
            2
        )

    )



    db.add(new_score)

    db.commit()

    db.refresh(new_score)


    return new_score