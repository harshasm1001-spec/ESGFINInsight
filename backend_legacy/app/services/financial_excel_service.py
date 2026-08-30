from sqlalchemy.orm import Session

import pandas as pd
import os


from app.models.financial_documents import FinancialDocument
from app.models.financial_extracted_data import FinancialExtractedData



# =====================================================
# MAIN CMIE VARIABLES
# =====================================================


FINANCIAL_MAP = {


    "Revenue":[

        "total income",
        "income from operations",
        "revenue from operations",
        "net sales",
        "sales"

    ],


    "Profit After Tax":[

        "profit after tax",
        "profit/(loss) after tax",
        "profit for the year",
        "net profit",
        "profit after taxation"

    ],


    "Total Assets":[

        "total assets"

    ],


    "Current Assets":[

        "current assets",
        "current assets and loans & advances",
        "current assets & loans"

    ],


    "Current Liabilities":[

        "current liabilities",
        "current liabilities & provisions",
        "current liabilities and provisions"

    ],


    "Cash & Bank Balance":[

        "cash and bank balance",
        "cash & bank balance",
        "cash balance",
        "bank balance"

    ],


    "Total Liabilities":[

        "total liabilities",
        "total outside liabilities",
        "outside liabilities"

    ]

}





# =====================================================
# EQUITY COMPONENTS
# Equity = Capital + Reserves
# =====================================================


CAPITAL_KEYWORDS=[

    "paid up equity capital",

    "paid-up equity capital",

    "paid up capital",

    "paid-up capital",

    "equity share capital",

    "share capital",

    "issued subscribed and paid up capital",

    "issued subscribed paid up capital"

]





RESERVE_KEYWORDS=[


    "reserves and funds",

    "reserves & funds",

    "reserves and surplus",

    "reserve and surplus",

    "reserves & surplus",

    "reserve",

    "reserves",

    "surplus",

    "retained earnings"


]






# =====================================================
# CLEAN VALUE
# =====================================================


def clean_value(value):

    try:

        if pd.isna(value):

            return None


        value=str(value)


        value=value.replace(",","")

        value=value.replace("(","-")

        value=value.replace(")","")

        value=value.strip()


        return float(value)


    except:

        return None







# =====================================================
# FIND YEAR COLUMN
# =====================================================


def get_target_column(df):


    for row in range(min(15,len(df))):

        for col,value in enumerate(df.iloc[row]):


            text=str(value).lower()


            if (

                "2025" in text

                or

                "mar-25" in text

                or

                "fy25" in text

                or

                "2024-25" in text

            ):


                return col



    # CMIE normally latest value column

    return 1







# =====================================================
# EXTRACT EXCEL
# =====================================================


def extract_excel_values(file_path):


    result={}


    capital=None

    reserves=None



    excel=pd.ExcelFile(file_path)



    print("READING FILE:",file_path)



    for sheet in excel.sheet_names:



        df=pd.read_excel(

            file_path,

            sheet_name=sheet,

            header=None

        )



        if df.empty:

            continue



        print("SHEET:",sheet)



        target_column=get_target_column(df)



        for row in range(len(df)):



            label=str(

                df.iloc[row,0]

            ).lower().strip()



            if label in ["","nan"]:

                continue



            value=clean_value(

                df.iloc[row,target_column]

            )



            if value is None:

                continue




            # -----------------------------
            # Normal Variables
            # -----------------------------


            for metric,keywords in FINANCIAL_MAP.items():



                if metric in result:

                    continue



                for keyword in keywords:



                    if keyword in label:



                        result[metric]=value


                        print(
                            "FOUND",
                            metric,
                            value
                        )


                        break





            # -----------------------------
            # CAPITAL
            # -----------------------------


            for keyword in CAPITAL_KEYWORDS:



                if keyword in label:


                    capital=value


                    print(
                        "FOUND CAPITAL",
                        capital
                    )


                    break





            # -----------------------------
            # RESERVES
            # -----------------------------


            for keyword in RESERVE_KEYWORDS:



                if keyword in label:


                    reserves=value


                    print(
                        "FOUND RESERVES",
                        reserves
                    )


                    break






    # =================================================
    # CREATE EQUITY
    # =================================================


    print(
        "CAPITAL FINAL:",
        capital
    )


    print(
        "RESERVES FINAL:",
        reserves
    )



    if capital is None:

        capital=0



    if reserves is None:

        reserves=0



    if capital==0 and reserves==0:


        raise Exception(

            "Capital and Reserves not found for Equity calculation"

        )



    result["Equity"]=capital+reserves



    print(

        "FINAL EQUITY:",

        result["Equity"]

    )



    return result







# =====================================================
# FIND FILE
# =====================================================


def find_file(document):


    folders=[

        "uploads/financial",

        "uploads"

    ]



    for folder in folders:


        if not os.path.exists(folder):

            continue



        for filename in os.listdir(folder):


            if filename.lower()==document.file_name.lower():


                return os.path.join(

                    folder,

                    filename

                )



    return None







# =====================================================
# COMPANY EXTRACTION
# =====================================================


def extract_company_financial_data(

    db:Session,

    company_id:int

):


    final_data={}



    documents=(

        db.query(FinancialDocument)

        .filter(

            FinancialDocument.company_id==company_id

        )

        .all()

    )



    if not documents:


        raise Exception(

            "No financial documents uploaded"

        )





    for document in documents:



        path=find_file(document)



        if path is None:


            raise Exception(

                f"File missing {document.file_name}"

            )



        extracted=extract_excel_values(path)



        final_data.update(extracted)







    REQUIRED=[


        "Revenue",

        "Profit After Tax",

        "Total Assets",

        "Current Assets",

        "Current Liabilities",

        "Cash & Bank Balance",

        "Total Liabilities",

        "Equity"

    ]





    missing=[]



    for item in REQUIRED:


        if item not in final_data:


            missing.append(item)




    if missing:


        raise Exception(

            f"Missing variables {missing}"

        )





    final_data={

        key:final_data[key]

        for key in REQUIRED

    }





    print(

        "FINAL 8 VARIABLES",

        final_data

    )






    saved=[]



    for metric,value in final_data.items():


        record=FinancialExtractedData(


            company_id=company_id,


            metric_name=metric,


            extracted_value=value,


            unit="Crores",


            evidence_text="Extracted from CMIE Prowess FY 2024-25",


            confidence_score=0.98


        )


        db.add(record)

        saved.append(record)



    db.commit()



    return saved