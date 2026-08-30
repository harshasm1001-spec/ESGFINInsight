from datetime import datetime

from sqlalchemy.orm import Session

from app.models.processing_queue import ProcessingQueue



# ---------------------------------------------------------
# Generate Queue Code
# ---------------------------------------------------------

def generate_queue_code(
    db: Session
):

    count = (
        db.query(ProcessingQueue)
        .count()
    )

    return f"QUE{count + 1:05d}"



# ---------------------------------------------------------
# Create Processing Queue
# ---------------------------------------------------------

def create_processing_queue(
    db: Session,
    document_id: int,
):

    queue = ProcessingQueue(

        document_id=document_id,

        queue_code=generate_queue_code(db),

        status="PENDING",

        created_at=datetime.utcnow()

    )


    db.add(queue)

    db.commit()

    db.refresh(queue)


    return queue



# ---------------------------------------------------------
# Get All Queue
# ---------------------------------------------------------

def get_all_processing_queue(
    db: Session
):

    return (
        db.query(ProcessingQueue)
        .order_by(
            ProcessingQueue.created_at.desc()
        )
        .all()
    )



# ---------------------------------------------------------
# Get Queue By ID
# ---------------------------------------------------------

def get_processing_queue(
    db: Session,
    queue_id: int
):

    return (
        db.query(ProcessingQueue)
        .filter(
            ProcessingQueue.id == queue_id
        )
        .first()
    )



# ---------------------------------------------------------
# Start Processing + AI Trigger
# ---------------------------------------------------------

def start_processing(
    db: Session,
    queue: ProcessingQueue
):

    from app.services.document_analysis_service import (
        process_document_analysis
    )


    try:

        # Change queue status

        queue.status = "PROCESSING"

        queue.started_at = datetime.utcnow()


        db.commit()

        db.refresh(queue)



        # -----------------------------
        # AI Document Intelligence Start
        # -----------------------------

        process_document_analysis(
            db=db,
            document_id=queue.document_id
        )



        # -----------------------------
        # Completed
        # -----------------------------

        queue.status = "COMPLETED"

        queue.completed_at = datetime.utcnow()

        queue.remarks = (
            "AI document analysis completed successfully"
        )


        db.commit()

        db.refresh(queue)



    except Exception as e:


        queue.status = "FAILED"

        queue.completed_at = datetime.utcnow()

        queue.remarks = str(e)


        db.commit()

        db.refresh(queue)



    return queue



# ---------------------------------------------------------
# Complete Processing
# ---------------------------------------------------------

def complete_processing(
    db: Session,
    queue: ProcessingQueue
):

    queue.status = "COMPLETED"

    queue.completed_at = datetime.utcnow()

    queue.remarks = (
        "Processing completed"
    )


    db.commit()

    db.refresh(queue)


    return queue



# ---------------------------------------------------------
# Fail Processing
# ---------------------------------------------------------

def fail_processing(
    db: Session,
    queue: ProcessingQueue,
    remarks: str
):

    queue.status = "FAILED"

    queue.completed_at = datetime.utcnow()

    queue.remarks = remarks


    db.commit()

    db.refresh(queue)


    return queue