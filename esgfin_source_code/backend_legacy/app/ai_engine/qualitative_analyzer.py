import re


# ---------------------------------------------------------
# ESG Qualitative Keyword Mapping
# 17 ESG Variables
# ---------------------------------------------------------

QUALITATIVE_PATTERNS = {


    "E1": [
        "climate risk",
        "climate strategy",
        "climate change",
        "net zero",
        "carbon reduction",
    ],


    "E2": [
        "energy management",
        "renewable energy",
        "solar energy",
        "energy efficiency",
    ],


    "E3": [
        "water conservation",
        "water recycling",
        "water reuse",
        "water management",
    ],


    "E4": [
        "waste reduction",
        "waste management",
        "circular economy",
        "recycling",
    ],


    "E5": [
        "environmental management system",
        "EMS",
        "ISO 14001",
        "environmental compliance",
    ],


    "S1": [
        "employee welfare",
        "employee wellbeing",
        "employee benefits",
    ],


    "S2": [
        "occupational health and safety",
        "safety management system",
        "workplace safety",
        "ISO 45001",
    ],


    "S3": [
        "employee training",
        "learning and development",
        "skill development",
    ],


    "S4": [
        "diversity",
        "equal opportunity",
        "inclusion",
    ],


    "S5": [
        "CSR",
        "community engagement",
        "social development",
    ],


    "G1": [
        "ESG policy",
        "sustainability policy",
        "sustainability framework",
    ],


    "G2": [
        "independent director",
        "board independence",
    ],


    "G3": [
        "anti corruption",
        "code of conduct",
        "ethics policy",
    ],


    "G4": [
        "enterprise risk management",
        "risk management framework",
    ],


    "G5": [
        "stakeholder engagement",
        "stakeholder communication",
    ],


    "G6": [
        "data privacy",
        "information security",
        "cyber security",
    ],


    "G7": [
        "regulatory compliance",
        "legal compliance",
        "compliance framework",
    ],

}




# ---------------------------------------------------------
# Sentence Split
# ---------------------------------------------------------

def split_sentences(text):

    return re.split(
        r'(?<=[.!?])\s+',
        text
    )




# ---------------------------------------------------------
# ESG Evidence Detection
# ---------------------------------------------------------

def detect_esg_evidence(
    extracted_text: str
):

    results = []


    sentences = split_sentences(
        extracted_text
    )


    for sentence in sentences:

        sentence_lower = sentence.lower()


        for variable, keywords in QUALITATIVE_PATTERNS.items():


            for keyword in keywords:


                if keyword.lower() in sentence_lower:


                    results.append({

                        "variable_code": variable,

                        "keyword": keyword,

                        "evidence": sentence.strip(),

                        "confidence": 0.90,

                    })


                    break



    return results





# ---------------------------------------------------------
# Sentiment Analysis
# ---------------------------------------------------------

def analyze_sentiment(
    text: str
):

    positive_words = [

        "implemented",
        "improved",
        "achieved",
        "reduced",
        "successful"

    ]


    negative_words = [

        "violation",
        "penalty",
        "incident",
        "failure"

    ]


    score = 0


    text = text.lower()


    for word in positive_words:

        if word in text:

            score += 1



    for word in negative_words:

        if word in text:

            score -= 1



    if score > 0:

        return "Positive"


    elif score < 0:

        return "Negative"


    return "Neutral"