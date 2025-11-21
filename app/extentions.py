import json
import csv
from openpyxl import load_workbook

def read_any_file(path):
    if path.endswith(".json"):
        with open(path, "r") as f:
            return json.load(f)
        
    elif path.endswith(".csv"):
        rows = []
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
        return rows
        
    elif path.endswith(".xlsx"):
        wb = load_workbook(path)
        sheet = wb.active
        data = []

        headers = []
        for cell in sheet[1]:
            headers.append(cell.value)

        for row in sheet.iter_rows(min_row=2, values_only=True):
            item = dict(zip(headers, row))
            data.append(item)

        return data
    
    else:
        return "Unsupported file format"
