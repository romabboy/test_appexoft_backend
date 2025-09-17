from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Query, Depends

from dto.google_sheet import GoogleSheetData
from utils.google_sheet import get_sheet_name_gid_map, read_sheet

router = APIRouter(
    prefix='/google_sheet',
    tags=['Google sheets']
)

@router.get('/sheets')
def get_sheets() -> list[str]:
    return list(get_sheet_name_gid_map())

@router.get('/sheet')
def get_sheet(sheet_data: Annotated[dict, Depends(read_sheet)]):
    return sheet_data