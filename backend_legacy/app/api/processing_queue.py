from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
)

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.services.processing_queue_service import (
    get_all_processing_queue,
    get_processing_queue,
    start_processing,
    complete_processing,
    fail_processing,
)


router = APIRouter(
    prefix="/processing-queue",
    tags=["Processing Queue"],
)



# =========================================================
# List Processing Queue
# =========================================================

@router.get("/")
def list_processing_queue(
    db: Session = Depends(get_db),
):

    return get_all_processing_queue(db)



# =========================================================
# Start Processing
# =========================================================

@router.put("/{queue_id}/start")
def start_processing_api(
    queue_id:int,
    db:Session = Depends(get_db),
):

    queue = get_processing_queue(
        db,
        queue_id
    )


    if queue is None:

        raise HTTPException(
            status_code=404,
            detail="Processing queue not found."
        )


    return start_processing(
        db,
        queue
    )



# =========================================================
# Complete Processing
# =========================================================

@router.put("/{queue_id}/complete")
def complete_processing_api(
    queue_id:int,
    db:Session = Depends(get_db),
):

    queue = get_processing_queue(
        db,
        queue_id
    )


    if queue is None:

        raise HTTPException(
            status_code=404,
            detail="Processing queue not found."
        )


    return complete_processing(
        db,
        queue
    )



# =========================================================
# Fail Processing
# =========================================================

@router.put("/{queue_id}/fail")
def fail_processing_api(
    queue_id:int,
    remarks:str,
    db:Session = Depends(get_db),
):

    queue = get_processing_queue(
        db,
        queue_id
    )


    if queue is None:

        raise HTTPException(
            status_code=404,
            detail="Processing queue not found."
        )


    return fail_processing(
        db,
        queue,
        remarks
    )