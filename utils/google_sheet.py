import pandas as pd

from dto.google_sheet import GoogleSheetData
from settings import settings

def get_sheet_csv_url(gid: str) -> str:
    return f"https://docs.google.com/spreadsheets/d/{settings.SHEET_ID}/export?format=csv&gid={gid}"

def get_sheet_name_gid_map():
    sheet_name_gid_map = {
        "case 1": "0",
        "case 2": "310051457",
        "case 3": "745212869",
        "case 4": "1856392825",
        "case 5": "1270347237",
        "case 6": "1316148462",
    }

    return sheet_name_gid_map

def read_sheet(sheet_name: str) -> GoogleSheetData:
    sheet_name_gid_map = get_sheet_name_gid_map()
    url = get_sheet_csv_url(sheet_name_gid_map.get(sheet_name))
    df = pd.read_csv(url, header=None)
    matrix = df.fillna(0).astype(int).values.tolist()

    return GoogleSheetData(sheet_name=sheet_name, data=matrix)


