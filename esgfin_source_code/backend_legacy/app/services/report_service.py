from sqlalchemy.orm import Session


from app.services.company_dashboard_service import (
    get_company_dashboard
)





def generate_executive_summary(

    db:Session,

    company_id:int

):


    dashboard = get_company_dashboard(

        db,

        company_id

    )


    integrated = dashboard.get(

        "Integrated_Assessment"

    )



    summary = {


        "company_id":

        company_id,


        "title":

        "ESGFIN Executive Summary",



        "overall_score":

        integrated.get("score")
        if integrated else None,



        "performance_category":

        integrated.get("category")
        if integrated else None,



        "key_message":

        "Assessment generated using Integrated ESG Readiness and Financial Compliance Framework"



    }


    return summary