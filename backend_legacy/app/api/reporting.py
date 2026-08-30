from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)


from fastapi.responses import FileResponse


from sqlalchemy.orm import Session


from app.database.session import get_db



from app.services.report_service import (
    generate_executive_summary
)



from app.services.pdf_report_service import (
    create_pdf_report
)



from app.services.excel_report_service import (
    create_excel_report
)



from app.services.chart_service import (
    get_dashboard_charts
)







# =======================================================
# Phase 14 - Reporting & Analytics Router
# =======================================================


router = APIRouter(

    prefix="/reports",

    tags=["Reporting & Analytics"]

)









# =======================================================
# Executive Summary
# =======================================================


@router.get("/summary/{company_id}")

def executive_summary(

    company_id:int,

    db:Session = Depends(get_db)

):


    try:


        summary = generate_executive_summary(

            db,

            company_id

        )


        return {


            "message":

            "Executive Summary Generated Successfully",



            "company_id":

            company_id,



            "summary":

            summary


        }



    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )









# =======================================================
# PDF Export
# =======================================================


@router.get("/pdf/{company_id}")

def export_pdf(

    company_id:int,

    db:Session = Depends(get_db)

):


    try:


        summary = generate_executive_summary(

            db,

            company_id

        )



        file_path = (

            f"ESGFIN_Report_{company_id}.pdf"

        )



        create_pdf_report(

            file_path,

            summary

        )



        return FileResponse(

            path=file_path,

            filename=file_path,

            media_type="application/pdf"

        )




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )









# =======================================================
# Excel Export
# =======================================================


@router.get("/excel/{company_id}")

def export_excel(

    company_id:int,

    db:Session = Depends(get_db)

):


    try:


        summary = generate_executive_summary(

            db,

            company_id

        )



        file_path = (

            f"ESGFIN_Report_{company_id}.xlsx"

        )



        create_excel_report(

            file_path,

            summary

        )



        return FileResponse(

            path=file_path,

            filename=file_path,

            media_type=

            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

        )




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )









# =======================================================
# Dashboard Charts API
# =======================================================


@router.get("/charts/{company_id}")

def dashboard_charts(

    company_id:int,

    db:Session = Depends(get_db)

):


    try:


        charts = get_dashboard_charts(

            db,

            company_id

        )


        return {


            "message":

            "Dashboard Chart Data Generated Successfully",



            "company_id":

            company_id,



            "charts":

            charts


        }




    except Exception as e:


        raise HTTPException(

            status_code=400,

            detail=str(e)

        )