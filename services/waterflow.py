def to_excel_coord(y: int, x: int) -> str:
    return f'{chr(ord('A') + x)}{y+1}'