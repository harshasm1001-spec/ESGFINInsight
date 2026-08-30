from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet





def create_pdf_report(

    file_path:str,

    summary:dict

):


    document = SimpleDocTemplate(

        file_path

    )


    styles = getSampleStyleSheet()


    content=[]



    content.append(

        Paragraph(

            "ESGFIN Insight Report",

            styles["Title"]

        )

    )


    content.append(

        Spacer(1,20)

    )



    for key,value in summary.items():


        content.append(

            Paragraph(

                f"{key}: {value}",

                styles["Normal"]

            )

        )


    document.build(content)



    return file_path