import os

from pypdf import PdfReader



def extract_pdf_content(file_path: str):


    # ---------------------------------
    # FIX WINDOWS PATH
    # ---------------------------------

    file_path = file_path.replace("\\", "/")


    # ---------------------------------
    # CREATE ABSOLUTE PATH
    # ---------------------------------

    if not os.path.isabs(file_path):

        base_dir = os.getcwd()

        file_path = os.path.join(
            base_dir,
            file_path
        )



    print(
        "READING PDF PATH:",
        file_path
    )



    if not os.path.exists(file_path):

        raise FileNotFoundError(
            f"Document file not found: {file_path}"
        )



    # ---------------------------------
    # READ PDF
    # ---------------------------------

    reader = PdfReader(
        file_path
    )



    total_pages = len(
        reader.pages
    )


    extracted_text = ""



    for page_number, page in enumerate(
        reader.pages,
        start=1
    ):


        try:

            text = page.extract_text()


            if text:


                extracted_text += (
                    f"\n\n--- PAGE {page_number} ---\n"
                )


                extracted_text += text



        except Exception:

            continue




    return {


        "total_pages": total_pages,


        "extracted_text": extracted_text


    }