import os

from pypdf import PdfReader



# ---------------------------------------------------------
# Extract PDF Text
# ---------------------------------------------------------

def extract_pdf_text(
    file_path: str
):

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            "PDF file not found."
        )


    reader = PdfReader(file_path)


    total_pages = len(
        reader.pages
    )


    extracted_text = ""


    for page_number, page in enumerate(reader.pages, start=1):

        try:

            page_text = page.extract_text()

            if page_text:

                extracted_text += (
                    f"\n\n--- PAGE {page_number} ---\n"
                )

                extracted_text += page_text


        except Exception:

            continue



    return {

        "total_pages": total_pages,

        "extracted_text": extracted_text

    }