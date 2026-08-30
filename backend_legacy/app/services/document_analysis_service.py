from sqlalchemy.orm import Session

from app.models.document_analysis import DocumentAnalysis
from app.models.document import Document

from app.ai_engine.pdf_processor import extract_pdf_content

from app.services.esg_quantitative_service import (
    process_quantitative_analysis,
)

from app.services.esg_qualitative_service import (
    process_qualitative_analysis,
)



def process_document_analysis(
    db: Session,
    document_id: int
):

    try:

        document = (
            db.query(Document)
            .filter(
                Document.id == document_id
            )
            .first()
        )


        if document is None:

            raise Exception(
                "Document not found"
            )


        print("DOCUMENT FOUND")
        print(document.file_path)



        # PDF EXTRACTION

        result = extract_pdf_content(
            document.file_path
        )


        print("PDF EXTRACTION DONE")
        print(result.keys())



        analysis = DocumentAnalysis(

            document_id=document.id,

            company_id=document.company_id,

            total_pages=result.get(
                "total_pages",
                0
            ),

            extracted_text=result.get(
                "extracted_text",
                ""
            ),

            processing_status="COMPLETED"

        )


        db.add(analysis)

        db.commit()

        db.refresh(analysis)



        print("DOCUMENT ANALYSIS SAVED")



        # QUANTITATIVE

        process_quantitative_analysis(

            db=db,

            document_id=document.id

        )


        print("QUANTITATIVE COMPLETED")



        # QUALITATIVE

        process_qualitative_analysis(

            db=db,

            document_id=document.id

        )


        print("QUALITATIVE COMPLETED")



        return analysis



    except Exception as e:

        print("AI ESG ERROR:")
        print(str(e))

        db.rollback()

        raise e