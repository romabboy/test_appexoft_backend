from services.waterflow import to_excel_coord

def find_ocean_cells(matrix: list[list[int]], height: int, width: int, starts: list[tuple[int, int]], moves: list[tuple[int, int]]):
    visited = set()
    stack = []

    for start in starts:
        stack.append(start)
        visited.add(start)

    while stack:
        current_x, current_y = stack.pop()
        current_value = matrix[current_x][current_y]

        for dx, dy in moves:
            x = current_x + dx
            y = current_y + dy

            if 0 <= x < height and 0 <= y < width and (x, y) not in visited and matrix[x][y] >= current_value:
                visited.add((x, y))
                stack.append((x, y))

    return visited

def find_waterflow_cells(matrix: list[list[int]]):
    height = len(matrix)
    width = len(matrix[0]) if height > 0 else 0

    moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    pacific_starts = [(0, j) for j in range(width)] + [(i, 0) for i in range(1, height)]
    atlantic_starts = [(height - 1, j) for j in range(width)] + [(i, width - 1) for i in range(height - 1)]

    pacific = find_ocean_cells(matrix, height, width, pacific_starts, moves)
    atlantic = find_ocean_cells(matrix, height, width, atlantic_starts, moves)
    common_coordinates = pacific & atlantic

    return [to_excel_coord(x, y) for x, y in common_coordinates]