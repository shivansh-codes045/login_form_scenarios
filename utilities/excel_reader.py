from openpyxl import load_workbook

def get_excel_data(file_path, sheet_name):

    workbook = load_workbook(file_path)

    sheet = workbook[sheet_name]

    rows = list(sheet.iter_rows(values_only=True))

    headers = rows[0]

    data = []

    for row in rows[1:]:
        data.append(dict(zip(headers, row)))

    return data