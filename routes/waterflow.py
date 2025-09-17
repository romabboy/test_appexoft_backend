from typing import Annotated
from fastapi import APIRouter
from fastapi.params import Depends

from dto.google_sheet import GoogleSheetData
from services.waterflow_calculator import find_waterflow_cells
from utils.google_sheet import read_sheet

router = APIRouter(
    prefix='/waterflow',
    tags=['Waterflow']
)

@router.get('/')
def get_cells(sheet_data: Annotated[GoogleSheetData, Depends(read_sheet)]):
    return find_waterflow_cells(sheet_data.data)
