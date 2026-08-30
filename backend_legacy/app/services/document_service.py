from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.document import Document

from app.schemas.document import (
    DocumentCreate,
    DocumentUpdate,
)



# ---------------------------------------------------------
# Generate Document Code
# ---------------------------------------------------------

def generate_document_code(
    db: Session
) -> str:

    total = (
        db.query(func.count(Document.id))
        .scalar()
        or 0
    )

    return f"DOC{total + 1:05d}"



# ---------------------------------------------------------
# Get Document by ID
# ---------------------------------------------------------

def get_document(
    db: Session,
    document_id: int,
) -> Document | None:

    return (

        db.query(Document)

        .filter(
            Document.id == document_id
        )

        .first()

    )



# ---------------------------------------------------------
# Get Document by Code
# ---------------------------------------------------------

def get_document_by_code(
    db: Session,
    document_code: str,
) -> Document | None:

    return (

        db.query(Document)

        .filter(
            Document.document_code == document_code
        )

        .first()

    )



# ---------------------------------------------------------
# Get All Documents
# ---------------------------------------------------------

def get_all_documents(
    db: Session,
):

    return (

        db.query(Document)

        .order_by(
            Document.upload_date.desc()
        )

        .all()

    )



# ---------------------------------------------------------
# Get Company Documents
# ---------------------------------------------------------

def get_company_documents(
    db: Session,
    company_id: int,
):

    return (

        db.query(Document)

        .filter(
            Document.company_id == company_id
        )

        .order_by(
            Document.upload_date.desc()
        )

        .all()

    )



# ---------------------------------------------------------
# Create Document
# ---------------------------------------------------------

def create_document(
    db: Session,
    document: DocumentCreate,
    original_filename: str,
    stored_filename: str,
    file_path: str,
    file_size: int,
    file_extension: str,
    uploaded_by: int,
) -> Document:


    db_document = Document(

        document_code=generate_document_code(db),

        company_id=document.company_id,

        document_type=document.document_type,

        original_filename=original_filename,

        stored_filename=stored_filename,

        file_path=file_path,

        file_size=file_size,

        file_extension=file_extension.lower(),

        uploaded_by=uploaded_by,

        is_active=True,

    )


    db.add(
        db_document
    )


    db.commit()

    db.refresh(
        db_document
    )


    return db_document




# ---------------------------------------------------------
# Replace Document
# ---------------------------------------------------------

def replace_document(
    db: Session,
    db_document: Document,
    original_filename: str,
    stored_filename: str,
    file_path: str,
    file_size: int,
    file_extension: str,
) -> Document:


    # ---------------------------------
    # Remove Old AI Analysis Records
    # ---------------------------------

    try:

        from app.models.document_analysis import DocumentAnalysis

        from app.models.esg_quantitative_analysis import (
            ESGQuantitativeAnalysis
        )


        db.query(
            ESGQuantitativeAnalysis
        ).filter(

            ESGQuantitativeAnalysis.document_id
            ==
            db_document.id

        ).delete()



        db.query(
            DocumentAnalysis
        ).filter(

            DocumentAnalysis.document_id
            ==
            db_document.id

        ).delete()



    except Exception:

        pass



    # ---------------------------------
    # Update Document Details
    # ---------------------------------

    db_document.original_filename = (
        original_filename
    )


    db_document.stored_filename = (
        stored_filename
    )


    db_document.file_path = (
        file_path
    )


    db_document.file_size = (
        file_size
    )


    db_document.file_extension = (
        file_extension.lower()
    )


    db.commit()

    db.refresh(
        db_document
    )


    return db_document




# ---------------------------------------------------------
# Update Document
# ---------------------------------------------------------

def update_document(
    db: Session,
    db_document: Document,
    document: DocumentUpdate,
) -> Document:


    updates = document.model_dump(
        exclude_unset=True
    )


    for key, value in updates.items():

        setattr(
            db_document,
            key,
            value
        )


    db.commit()

    db.refresh(
        db_document
    )


    return db_document




# ---------------------------------------------------------
# Activate Document
# ---------------------------------------------------------

def activate_document(
    db: Session,
    db_document: Document,
) -> Document:


    db_document.is_active = True


    db.commit()

    db.refresh(
        db_document
    )


    return db_document




# ---------------------------------------------------------
# Deactivate Document
# ---------------------------------------------------------

def deactivate_document(
    db: Session,
    db_document: Document,
) -> Document:


    db_document.is_active = False


    db.commit()

    db.refresh(
        db_document
    )


    return db_document