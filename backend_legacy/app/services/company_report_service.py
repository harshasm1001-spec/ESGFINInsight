from sqlalchemy.orm import Session


from app.services.company_dashboard_service import (
    get_company_dashboard
)





def generate_company_report(

    db: Session,

    company_id:int

):


    dashboard = get_company_dashboard(

        db=db,

        company_id=company_id

    )


    report = {


        "company_id":

        company_id,


        "report_title":

        "ESGFIN Integrated Assessment Report",



        "assessment_summary":

        dashboard,



        "generated_by":

        "ESGFIN Insight Platform"


    }


    return report