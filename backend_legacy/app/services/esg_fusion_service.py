from sqlalchemy.orm import Session

from app.models.esg_variable import ESGVariable
from app.models.esg_qualitative_analysis import ESGQualitativeAnalysis
from app.models.esg_quantitative_analysis import ESGQuantitativeAnalysis
from app.models.esg_scores import ESGScore



def check_qualitative_evidence(
    db: Session,
    document_id: int,
    variable_id: int
):

    result = (
        db.query(ESGQualitativeAnalysis)
        .filter(
            ESGQualitativeAnalysis.document_id == document_id,
            ESGQualitativeAnalysis.variable_id == variable_id
        )
        .first()
    )

    return 1 if result else 0



def check_quantitative_evidence(
    db: Session,
    document_id: int,
    variable_id: int
):

    result = (
        db.query(ESGQuantitativeAnalysis)
        .filter(
            ESGQuantitativeAnalysis.document_id == document_id,
            ESGQuantitativeAnalysis.variable_id == variable_id
        )
        .first()
    )

    return 1 if result else 0



def calculate_fusion_score(
    qualitative_score,
    quantitative_score
):

    if qualitative_score + quantitative_score >= 1:
        return 1

    return 0



def generate_esg_score(
    db: Session,
    document_id: int
):

    variables = (
        db.query(ESGVariable)
        .all()
    )


    environmental = []
    social = []
    governance = []


    for variable in variables:


        qualitative = check_qualitative_evidence(
            db,
            document_id,
            variable.id
        )


        quantitative = check_quantitative_evidence(
            db,
            document_id,
            variable.id
        )


        final_score = calculate_fusion_score(
            qualitative,
            quantitative
        )


        if variable.pillar == "Environmental":

            environmental.append(final_score)


        elif variable.pillar == "Social":

            social.append(final_score)


        elif variable.pillar == "Governance":

            governance.append(final_score)



    environmental_score = (
        sum(environmental) / len(environmental)
    ) * 100


    social_score = (
        sum(social) / len(social)
    ) * 100


    governance_score = (
        sum(governance) / len(governance)
    ) * 100



    final_esg_score = (
        environmental_score
        +
        social_score
        +
        governance_score
    ) / 3



    score = ESGScore(

        document_id=document_id,

        environmental_score=environmental_score,

        social_score=social_score,

        governance_score=governance_score,

        final_esg_score=final_esg_score

    )


    db.add(score)

    db.commit()

    db.refresh(score)


    return score