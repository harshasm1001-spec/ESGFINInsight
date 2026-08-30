import os
import shutil
from pathlib import Path

from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    UploadFile,
    status,
)

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.models.document import DocumentType

from app.schemas.document import (
    DocumentCreate,
    DocumentResponse,
)

from app.services.document_service import (
    activate_document,
    create_document,
    deactivate_document,
    get_all_documents,
    get_company_documents,
    get_document,
    replace_document,
)

from app.services.processing_queue_service import (
    create_processing_queue,
    start_processing,
)


UPLOAD_DIRECTORY = "uploads"

Path(
    UPLOAD_DIRECTORY
).mkdir(
    parents=True,
    exist_ok=True,
)


router = APIRouter(
    prefix="/documents",
    tags=["Document Management"],
)



# =========================================================
# Upload Document
# =========================================================

@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_document(
    company_id: int = Form(...),
    document_type: DocumentType = Form(...),
    uploaded_by: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    extension = os.path.splitext(
        file.filename
    )[1].lower()



    # -----------------------------
    # File Validation
    # -----------------------------

    if document_type == DocumentType.BRSR:

        if extension != ".pdf":

            raise HTTPException(
                status_code=400,
                detail="BRSR document must be PDF.",
            )


    elif document_type in (

        DocumentType.BALANCE_SHEET,
        DocumentType.INCOME_STATEMENT,

    ):

        if extension not in [
            ".xls",
            ".xlsx",
        ]:

            raise HTTPException(
                status_code=400,
                detail="Financial statements must be Excel files.",
            )


    else:

        raise HTTPException(
            status_code=400,
            detail="Invalid document type.",
        )



    # -----------------------------
    # Save File
    # -----------------------------

    stored_filename = (

        f"{company_id}_{document_type.value}_{file.filename}"

    )


    file_path = os.path.join(
        UPLOAD_DIRECTORY,
        stored_filename,
    )



    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer,
        )



    file_size = os.path.getsize(
        file_path
    )



    # -----------------------------
    # Save Document Database
    # -----------------------------

    document = DocumentCreate(

        company_id=company_id,

        document_type=document_type,

    )



    saved_document = create_document(

        db=db,

        document=document,

        original_filename=file.filename,

        stored_filename=stored_filename,

        file_path=file_path,

        file_size=file_size,

        file_extension=extension,

        uploaded_by=uploaded_by,

    )



    # -----------------------------
    # Automatic Processing Queue
    # -----------------------------

    queue = create_processing_queue(

        db=db,

        document_id=saved_document.id,

    )



    # -----------------------------
    # Start AI Processing
    # -----------------------------

    start_processing(

        db=db,

        queue=queue,

    )



    return saved_document





# =========================================================
# Replace Document
# =========================================================

@router.put(
    "/{document_id}/replace",
    response_model=DocumentResponse,
)
async def replace_document_api(
    document_id:int,
    uploaded_by:int = Form(...),
    file:UploadFile = File(...),
    db:Session = Depends(get_db),
):

    document = get_document(
        db,
        document_id,
    )


    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )



    extension = os.path.splitext(
        file.filename
    )[1].lower()



    if document.document_type == DocumentType.BRSR.value:

        if extension != ".pdf":

            raise HTTPException(
                status_code=400,
                detail="BRSR document must be PDF.",
            )



    elif document.document_type in (

        DocumentType.BALANCE_SHEET.value,

        DocumentType.INCOME_STATEMENT.value,

    ):

        if extension not in [

            ".xls",
            ".xlsx",

        ]:

            raise HTTPException(
                status_code=400,
                detail="Financial statements must be Excel files.",
            )



    if os.path.exists(
        document.file_path
    ):

        os.remove(
            document.file_path
        )



    stored_filename = (

        f"{document.company_id}_{document.document_type}_{file.filename}"

    )


    file_path = os.path.join(

        UPLOAD_DIRECTORY,

        stored_filename,

    )



    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer,
        )



    file_size = os.path.getsize(
        file_path
    )



    document.uploaded_by = uploaded_by



    return replace_document(

        db=db,

        db_document=document,

        original_filename=file.filename,

        stored_filename=stored_filename,

        file_path=file_path,

        file_size=file_size,

        file_extension=extension,

    )





# =========================================================
# Get All Documents
# =========================================================

@router.get(
    "/",
    response_model=list[DocumentResponse],
)
def list_documents(
    db:Session = Depends(get_db),
):

    return get_all_documents(
        db
    )





# =========================================================
# Get Document Details
# =========================================================

@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
)
def get_document_details(
    document_id:int,
    db:Session = Depends(get_db),
):

    document = get_document(
        db,
        document_id,
    )


    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )


    return document





# =========================================================
# Company Documents
# =========================================================

@router.get(
    "/company/{company_id}",
    response_model=list[DocumentResponse],
)
def company_documents(
    company_id:int,
    db:Session = Depends(get_db),
):

    return get_company_documents(
        db,
        company_id,
    )





# =========================================================
# Activate Document
# =========================================================

@router.put(
    "/{document_id}/activate",
    response_model=DocumentResponse,
)
def activate_document_api(
    document_id:int,
    db:Session = Depends(get_db),
):

    document = get_document(
        db,
        document_id,
    )


    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )


    return activate_document(
        db,
        document,
    )





# =========================================================
# Deactivate Document
# =========================================================

@router.put(
    "/{document_id}/deactivate",
    response_model=DocumentResponse,
)
def deactivate_document_api(
    document_id:int,
    db:Session = Depends(get_db),
):

    document = get_document(
        db,
        document_id,
    )


    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )


    return deactivate_document(
        db,
        document,
    )