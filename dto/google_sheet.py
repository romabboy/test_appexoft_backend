from pydantic import BaseModel

class GoogleSheetData(BaseModel):
    sheet_name: str
    data: list[list[int]]