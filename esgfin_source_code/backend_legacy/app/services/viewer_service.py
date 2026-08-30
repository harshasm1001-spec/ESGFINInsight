from sqlalchemy.orm import Session


from app.models.company import Company

from app.models.integrated_assessment import IntegratedAssessment





def search_companies(

    db:Session,

    keyword:str

):


    companies = (

        db.query(Company)

        .filter(

            Company.name.ilike(

                f"%{keyword}%"

            )

        )

        .all()

    )


    return companies






def get_company_ranking(

    db:Session

):


    rankings = (

        db.query(IntegratedAssessment)

        .order_by(

            IntegratedAssessment.integrated_score.desc()

        )

        .all()

    )


    return rankings






def compare_companies(

    db:Session,

    company_ids:list

):


    results=[]


    for company_id in company_ids:


        assessment=(

            db.query(IntegratedAssessment)

            .filter(

                IntegratedAssessment.company_id==company_id

            )

            .first()

        )


        results.append(

            assessment

        )


    return results