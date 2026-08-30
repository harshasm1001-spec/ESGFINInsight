from sqlalchemy.orm import Session

from app.models.esg_keyword_mapping import ESGKeywordMapping
from app.models.esg_variable import ESGVariable



ESG_KEYWORDS = {


    "E1": [
        "climate risk",
        "climate strategy",
        "climate change",
        "carbon reduction",
        "net zero",
        "emission reduction",
        "TCFD",
    ],


    "E2": [
        "energy management",
        "renewable energy",
        "solar energy",
        "wind energy",
        "clean energy",
        "energy efficiency",
        "energy conservation",
    ],


    "E3": [
        "water conservation",
        "water management",
        "water recycling",
        "water reuse",
        "water consumption",
        "water efficiency",
    ],


    "E4": [
        "waste reduction",
        "waste management",
        "circular economy",
        "recycling",
        "waste recycling",
        "zero waste",
    ],


    "E5": [
        "environmental management system",
        "EMS",
        "environmental compliance",
        "ISO 14001",
        "environmental policy",
    ],



    "S1": [
        "employee welfare",
        "employee benefits",
        "employee wellbeing",
        "welfare programme",
        "employee engagement",
    ],


    "S2": [
        "occupational health and safety",
        "health and safety",
        "safety management system",
        "ISO 45001",
        "LTIFR",
        "safety incidents",
    ],


    "S3": [
        "employee training",
        "learning and development",
        "skill development",
        "training hours",
        "capacity building",
    ],


    "S4": [
        "diversity",
        "equal opportunity",
        "gender diversity",
        "inclusion",
        "women employees",
    ],


    "S5": [
        "community engagement",
        "CSR",
        "corporate social responsibility",
        "social development",
        "community programme",
    ],



    "G1": [
        "ESG policy",
        "sustainability policy",
        "board approved ESG policy",
        "sustainability framework",
    ],


    "G2": [
        "independent director",
        "board independence",
        "independent board oversight",
    ],


    "G3": [
        "anti corruption",
        "code of conduct",
        "ethics policy",
        "whistleblower",
        "bribery prevention",
    ],


    "G4": [
        "enterprise risk management",
        "risk management framework",
        "business risk",
        "risk assessment",
    ],


    "G5": [
        "stakeholder engagement",
        "stakeholder communication",
        "stakeholder management",
    ],


    "G6": [
        "data privacy",
        "information security",
        "cyber security",
        "data protection",
    ],


    "G7": [
        "regulatory compliance",
        "legal compliance",
        "compliance framework",
        "regulatory requirements",
    ]

}





def seed_esg_keywords(
    db: Session
):


    for code, keywords in ESG_KEYWORDS.items():


        variable = (
            db.query(ESGVariable)
            .filter(
                ESGVariable.code == code
            )
            .first()
        )


        if variable is None:

            continue



        for keyword in keywords:


            existing = (
                db.query(ESGKeywordMapping)
                .filter(
                    ESGKeywordMapping.variable_id == variable.id,
                    ESGKeywordMapping.keyword == keyword
                )
                .first()
            )


            if existing is None:


                mapping = ESGKeywordMapping(

                    variable_id=variable.id,

                    keyword=keyword,

                    keyword_type="ESG_TERM",

                    importance=1.0

                )


                db.add(mapping)



    db.commit()