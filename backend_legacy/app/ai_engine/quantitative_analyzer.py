import re



# ---------------------------------------------------------
# ESG Quantitative Patterns
# ---------------------------------------------------------

QUANTITATIVE_PATTERNS = {


    "Energy Consumption": [

        "energy consumption",
        "energy consumed",
        "electricity consumption",
        "power consumption",

    ],


    "Renewable Energy": [

        "renewable energy",
        "solar energy",
        "clean energy",

    ],


    "Water Consumption": [

        "water consumption",
        "water withdrawal",
        "water usage",

    ],


    "Water Recycling": [

        "water recycled",
        "water recycling",
        "water reuse",

    ],


    "Waste Generated": [

        "waste generated",
        "total waste",
        "hazardous waste",

    ],


    "Waste Recycling": [

        "waste recycled",
        "recycling",

    ],


    "Carbon Emission": [

        "carbon emission",
        "ghg emission",
        "greenhouse gas",

    ],


    "Employee Count": [

        "total employees",
        "number of employees",
        "workforce",

    ],


    "Female Employees": [

        "female employees",
        "women employees",
        "women workforce",

    ],


    "Training Hours": [

        "training hours",
        "learning hours",

    ],


    "Safety Incidents": [

        "safety incidents",
        "accidents",
        "injuries",

    ],


    "CSR Spending": [

        "csr expenditure",
        "csr spending",
        "corporate social responsibility",

    ]

}





# ---------------------------------------------------------
# Extract Numbers
# ---------------------------------------------------------

def extract_numbers(text):


    pattern = r"\d+(?:\.\d+)?"

    return re.findall(
        pattern,
        text
    )





# ---------------------------------------------------------
# Detect Units
# ---------------------------------------------------------

def detect_unit(sentence):


    units = [

        "%",

        "tonnes",

        "tons",

        "kg",

        "kwh",

        "mwh",

        "litres",

        "kl",

        "crore",

        "million",

    ]


    for unit in units:

        if unit.lower() in sentence.lower():

            return unit


    return None





# ---------------------------------------------------------
# Quantitative Analysis
# ---------------------------------------------------------

def analyze_quantitative_data(
    extracted_text:str
):


    results = []


    sentences = extracted_text.split(".")



    for sentence in sentences:


        sentence_lower = sentence.lower()



        for metric, keywords in QUANTITATIVE_PATTERNS.items():


            matched = False


            for keyword in keywords:


                if keyword in sentence_lower:

                    matched = True

                    break



            if matched:


                numbers = extract_numbers(
                    sentence
                )


                if numbers:


                    for value in numbers:


                        results.append({

                            "metric_name": metric,

                            "value": float(value),

                            "unit": detect_unit(sentence),

                            "evidence": sentence.strip(),

                            "confidence": 0.85

                        })



    return results