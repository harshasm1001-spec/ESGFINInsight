from sqlalchemy.orm import Session

from app.models.esg_gap_analysis import ESGGapAnalysis



RECOMMENDATION_MAP = {


    "Climate Risk & Climate Strategy":

    """
    Establish climate risk assessment framework.
    Define climate-related targets and emission reduction strategies.
    Improve climate risk disclosure aligned with BRSR requirements.
    """,



    "Energy Management & Renewable Energy Programme":

    """
    Increase renewable energy adoption.
    Implement energy efficiency initiatives.
    Track energy consumption and carbon reduction targets.
    """,



    "Water Conservation & Recycling System":

    """
    Develop water conservation strategies.
    Implement water recycling and reuse systems.
    Monitor water consumption performance.
    """,



    "Waste Reduction & Circular Economy Programme":

    """
    Introduce waste reduction initiatives.
    Improve recycling practices.
    Develop circular economy strategies.
    """,



    "Environmental Management System (EMS) / Environmental Compliance Framework":

    """
    Strengthen environmental management systems.
    Improve environmental compliance monitoring.
    Align environmental practices with recognised standards.
    """,



    "Employee Welfare Programme":

    """
    Strengthen employee welfare benefits.
    Improve employee engagement and workplace support systems.
    """,



    "Occupational Health & Safety Management System":

    """
    Improve workplace safety management.
    Implement occupational health and safety monitoring systems.
    """,



    "Employee Learning & Development Programme":

    """
    Establish employee training programmes.
    Increase skill development and learning opportunities.
    """,



    "Diversity & Equal Opportunity Policy":

    """
    Improve diversity initiatives.
    Establish equal opportunity policies and inclusion programmes.
    """,



    "Community Engagement & CSR Programme":

    """
    Enhance CSR initiatives.
    Improve community development programmes and impact measurement.
    """,



    "Board-approved ESG & Sustainability Policies":

    """
    Develop board-approved ESG policies.
    Improve sustainability governance framework.
    """,



    "Independent Board Oversight":

    """
    Strengthen board-level ESG supervision.
    Establish independent oversight mechanisms.
    """,



    "Anti-corruption & Code of Conduct":

    """
    Strengthen ethical governance practices.
    Improve anti-corruption controls and employee awareness.
    """,



    "Enterprise Risk Management Framework":

    """
    Improve enterprise risk management.
    Integrate ESG risks into business risk assessment.
    """,



    "Stakeholder Engagement Mechanism":

    """
    Improve stakeholder communication.
    Establish structured stakeholder engagement processes.
    """,



    "Information Security & Data Privacy Governance":

    """
    Strengthen cybersecurity controls.
    Improve data privacy governance practices.
    """,



    "Regulatory & Legal Compliance Framework":

    """
    Improve regulatory monitoring.
    Strengthen legal compliance management systems.
    """

}





def generate_recommendations(

    db: Session,

    document_id: int

):


    # ------------------------------------
    # Fetch only current missing gaps
    # ------------------------------------

    gaps = (

        db.query(ESGGapAnalysis)

        .filter(

            ESGGapAnalysis.document_id == document_id,

            ESGGapAnalysis.status == "Missing"

        )

        .all()

    )



    updated = []

    seen = set()



    for gap in gaps:


        if not gap.gap_description:

            continue



        variable_name = (

            gap.gap_description

            .replace(

                " evidence not found",

                ""

            )

            .strip()

        )



        # Prevent duplicate recommendation generation

        if variable_name in seen:

            continue


        seen.add(variable_name)



        recommendation = (

            RECOMMENDATION_MAP.get(

                variable_name,

                "Improve ESG practices and strengthen disclosure framework."

            )

        )



        gap.recommendation = recommendation



        updated.append(gap)



    db.commit()



    return updated