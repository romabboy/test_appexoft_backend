import services.waterflow_calculator as waterflow

waterflow.to_excel_coord = lambda x, y: f"{x},{y}"

def mock_to_excel_coord(x, y):
    return f"{x},{y}"


def test_find_ocean_cells_basic():
    matrix = [
        [1, 2],
        [4, 3]
    ]
    starts = [(0, 0)]
    moves = [(0, 1), (1, 0)]
    visited = waterflow.find_ocean_cells(matrix, 2, 2, starts, moves)
    assert visited == {(0, 0), (0, 1), (1, 1), (1, 0)}

def test_find_waterflow_cells_example():
    matrix = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]
    result = waterflow.find_waterflow_cells(matrix)
    expected = ['0,4', '1,3', '1,4', '2,2', '3,0', '3,1', '4,0']
    assert set(result) == set(expected)

def test_find_waterflow_cells_empty():
    matrix = []
    result = waterflow.find_waterflow_cells(matrix)
    assert result == []

def test_find_waterflow_cells_single_cell():
    matrix = [[42]]
    result = waterflow.find_waterflow_cells(matrix)
    assert result == ['0,0']
