import re



# ---------------------------------------------------------
# ESG Qualitative Keyword Mapping
# Based on 17 ESG Variables
# ---------------------------------------------------------

QUALITATIVE_PATTERNS = {


    "E1": [
        "climate risk",
        "climate strategy",
        "climate change",
        "net zero",
        "carbon reduction",
        "emission reduction",
    ],


    "E2": [
        "energy management",
        "renewable energy",
        "solar",
        "wind energy",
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
        "welfare programme",
    ],


    "S2": [
        "occupational health and safety",
        "safety management system",
        "ISO 45001",
        "workplace safety",
    ],


    "S3": [
        "learning and development",
        "employee training",
        "skill development",
        "capacity building",
    ],


    "S4": [
        "diversity",
        "equal opportunity",
        "gender diversity",
        "inclusion",
    ],


    "S5": [
        "CSR",
        "community engagement",
        "social development",
        "community programme",
    ],



    "G1": [
        "ESG policy",
        "sustainability policy",
        "sustainability framework",
    ],


    "G2": [
        "independent director",
        "board independence",
        "independent board",
    ],


    "G3": [
        "anti corruption",
        "code of conduct",
        "ethics policy",
        "whistleblower",
    ],


    "G4": [
        "enterprise risk management",
        "risk management framework",
        "risk assessment",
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
# Keyword Detection
# ---------------------------------------------------------

def detect_esg_evidence(
    extracted_text:str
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
# Simple Sentiment Analysis
# ---------------------------------------------------------

def analyze_sentiment(text):


    positive_words = [

        "improved",

        "achieved",

        "implemented",

        "reduced",

        "successful",

    ]


    negative_words = [

        "incident",

        "violation",

        "penalty",

        "failure",

    ]



    score = 0



    for word in positive_words:

        if word in text.lower():

            score += 1



    for word in negative_words:

        if word in text.lower():

            score -= 1



    if score > 0:

        return "Positive"


    elif score < 0:

        return "Negative"


    return "Neutral"