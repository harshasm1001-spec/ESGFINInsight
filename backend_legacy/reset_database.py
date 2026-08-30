from app.database.session import SessionLocal

from app.models.user import User

from app.models.document import Document

from app.models.processing_queue import ProcessingQueue

import os
import shutil



db = SessionLocal()



try:


    print("Starting reset...")



    # DELETE PROCESSING QUEUE

    deleted_queue = db.query(
        ProcessingQueue
    ).delete()


    print(
        f"Deleted processing queue: {deleted_queue}"
    )





    # DELETE DOCUMENTS

    deleted_documents = db.query(
        Document
    ).delete()


    print(
        f"Deleted documents: {deleted_documents}"
    )





    # DELETE USERS

    deleted_users = db.query(
        User
    ).delete()


    print(
        f"Deleted users: {deleted_users}"
    )




    db.commit()





    # CLEAR UPLOAD FILES

    upload_folder = "uploads"



    if os.path.exists(upload_folder):


        for root, dirs, files in os.walk(upload_folder):


            for file in files:


                file_path = os.path.join(
                    root,
                    file
                )


                try:

                    os.remove(file_path)


                except Exception as file_error:

                    print(
                        "Could not delete:",
                        file_path,
                        file_error
                    )



        print(
            "Upload files cleared"
        )


    else:


        os.makedirs(upload_folder)


        print(
            "Uploads folder created"
        )






    print(
        "RESET COMPLETED SUCCESSFULLY"
    )





except Exception as e:


    db.rollback()


    print(
        "RESET FAILED:",
        e
    )





finally:


    db.close()