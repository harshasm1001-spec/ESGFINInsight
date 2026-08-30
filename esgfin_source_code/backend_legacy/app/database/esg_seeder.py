from sqlalchemy.orm import Session

from app.models.esg_variable import ESGVariable



ESG_VARIABLES = [

    # Environmental

    {
        "code": "E1",
        "pillar": "Environmental",
        "variable_name": "Climate Risk & Climate Strategy",
    },

    {
        "code": "E2",
        "pillar": "Environmental",
        "variable_name": "Energy Management & Renewable Energy Programme",
    },

    {
        "code": "E3",
        "pillar": "Environmental",
        "variable_name": "Water Conservation & Recycling System",
    },

    {
        "code": "E4",
        "pillar": "Environmental",
        "variable_name": "Waste Reduction & Circular Economy Programme",
    },

    {
        "code": "E5",
        "pillar": "Environmental",
        "variable_name": "Environmental Management System (EMS) / Environmental Compliance Framework",
    },


    # Social

    {
        "code": "S1",
        "pillar": "Social",
        "variable_name": "Employee Welfare Programme",
    },

    {
        "code": "S2",
        "pillar": "Social",
        "variable_name": "Occupational Health & Safety Management System",
    },

    {
        "code": "S3",
        "pillar": "Social",
        "variable_name": "Employee Learning & Development Programme",
    },

    {
        "code": "S4",
        "pillar": "Social",
        "variable_name": "Diversity & Equal Opportunity Policy",
    },

    {
        "code": "S5",
        "pillar": "Social",
        "variable_name": "Community Engagement & CSR Programme",
    },


    # Governance

    {
        "code": "G1",
        "pillar": "Governance",
        "variable_name": "Board-approved ESG & Sustainability Policies",
    },

    {
        "code": "G2",
        "pillar": "Governance",
        "variable_name": "Independent Board Oversight",
    },

    {
        "code": "G3",
        "pillar": "Governance",
        "variable_name": "Anti-corruption & Code of Conduct",
    },

    {
        "code": "G4",
        "pillar": "Governance",
        "variable_name": "Enterprise Risk Management Framework",
    },

    {
        "code": "G5",
        "pillar": "Governance",
        "variable_name": "Stakeholder Engagement Mechanism",
    },

    {
        "code": "G6",
        "pillar": "Governance",
        "variable_name": "Information Security & Data Privacy Governance",
    },

    {
        "code": "G7",
        "pillar": "Governance",
        "variable_name": "Regulatory & Legal Compliance Framework",
    },

]



def seed_esg_variables(
    db: Session
):

    for item in ESG_VARIABLES:

        existing = (
            db.query(ESGVariable)
            .filter(
                ESGVariable.code == item["code"]
            )
            .first()
        )


        if not existing:

            variable = ESGVariable(
                **item
            )

            db.add(variable)


    db.commit()