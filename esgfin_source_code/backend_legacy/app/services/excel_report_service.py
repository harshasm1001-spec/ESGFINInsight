from openpyxl import Workbook





def create_excel_report(

    file_path:str,

    summary:dict

):


    workbook = Workbook()


    sheet = workbook.active


    sheet.title="ESGFIN Report"



    row=1


    for key,value in summary.items():


        sheet.cell(

            row=row,

            column=1,

            value=key

        )


        sheet.cell(

            row=row,

            column=2,

            value=str(value)

        )


        row +=1



    workbook.save(file_path)


    return file_path