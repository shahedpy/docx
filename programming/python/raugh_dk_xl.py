import io
import xlsxwriter
from django.http import HttpResponse


# def export_excel(model_field_tuple, columns_list, file_name):
#     output = io.BytesIO()
#
#     workbook = xlsxwriter.Workbook(output)
#     worksheet = workbook.add_worksheet()
#
#     # Sheet header, first row
#     row_num = 0
#
#     for col_num in range(len(columns_list)):
#         worksheet.write(row_num, col_num, columns_list[col_num])
#
#     # Sheet body, remaining rows
#
#     rows = model_field_tuple
#     for row in rows:
#         row_num += 1
#         for col_num in range(len(row)):
#             worksheet.write(row_num, col_num, row[col_num])
#
#     workbook.close()
#     output.seek(0)
#
#     filename = file_name + "_date(%s_%m_%y).xlsx"
#
#     response = HttpResponse(
#         output,
#         content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' # noqa
#     )
#     response['Content-Disposition'] = 'attachment; filename=%s' % filename
#     print(response)
#
#     return response

def export_excel():
    # Create an in-memory output file for the new workbook.
    output = io.BytesIO()

    # Even though the final file will be in memory the module uses temp
    # files during assembly for efficiency. To avoid this on servers that
    # don't allow temp files, for example the Google APP Engine, set the
    # 'in_memory' Workbook() constructor option as shown in the docs.
    workbook = xlsxwriter.Workbook(output)
    worksheet = workbook.add_worksheet()

    # Get some data to write to the spreadsheet.
    data = [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]

    # Write some test data.
    for row_num, columns in enumerate(data):
        for col_num, cell_data in enumerate(columns):
            worksheet.write(row_num, col_num, cell_data)

    # Close the workbook before sending the data.
    workbook.close()

    # Rewind the buffer.
    output.seek(0)

    # Set up the Http response.
    filename = 'django_simple.xls'
    response = HttpResponse(
        output,
        content_type='application/vnd.openxm'
                     'lformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=%s' % filename

    return response
