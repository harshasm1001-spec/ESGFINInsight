from sqlalchemy.orm import Session

from app.models.esg_variable import ESGVariable
from app.models.esg_gap_analysis import ESGGapAnalysis
from app.models.esg_qualitative_analysis import ESGQualitativeAnalysis
from app.models.esg_quantitative_analysis import ESGQuantitativeAnalysis



def check_variable_availability(
    db: Session,
    document_id: int,
    variable_id: int
):


    qualitative = (

        db.query(ESGQualitativeAnalysis)

        .filter(

            ESGQualitativeAnalysis.document_id == document_id,

            ESGQualitativeAnalysis.variable_id == variable_id

        )

        .first()

    )



    quantitative = (

        db.query(ESGQuantitativeAnalysis)

        .filter(

            ESGQuantitativeAnalysis.document_id == document_id,

            ESGQuantitativeAnalysis.variable_id == variable_id

        )

        .first()

    )



    if qualitative or quantitative:

        return True


    return False





def generate_gap_analysis(

    db: Session,

    document_id: int

):


    # ---------------------------------
    # Remove previous analysis
    # ---------------------------------

    db.query(ESGGapAnalysis)\
        .filter(
            ESGGapAnalysis.document_id == document_id
        )\
        .delete()



    db.commit()



    # ---------------------------------
    # Generate fresh gap analysis
    # ---------------------------------

    variables = (

        db.query(ESGVariable)

        .all()

    )



    results = []



    for variable in variables:



        available = check_variable_availability(

            db,

            document_id,

            variable.id

        )



        if available:


            status = "Available"

            gap_description = None

            recommendation = None



        else:


            status = "Missing"


            gap_description = (

                f"{variable.variable_name} "
                "evidence not found"

            )


            recommendation = (

                f"Improve {variable.variable_name} "
                "framework and disclosure practices."

            )



        gap = ESGGapAnalysis(


            document_id=document_id,


            variable_id=variable.id,


            status=status,


            gap_description=gap_description,


            recommendation=recommendation

        )



        db.add(gap)


        results.append(gap)



    db.commit()



    return results