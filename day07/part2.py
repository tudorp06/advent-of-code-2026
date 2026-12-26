"""Gaussian elimination implementation developed with substantial assistant guidance."""
import sys
from fractions import Fraction
from part1 import parse_input


def gaussian(matrix, target: int) -> tuple[int, int]:
    n = len(matrix[0]) - 2
    m = len(matrix)
    matrix = [list(map(Fraction, row)) for row in matrix]
    columns = [i for i in range(n) if i != target]
    columns.append(target)
    pivot_row = 0

    for col in columns:
        selected = None
        for r in range(pivot_row, m):
            if matrix[r][col] != 0:
                selected = r
                break
        if selected is None:
            continue

        matrix[pivot_row], matrix[selected] = matrix[selected], matrix[pivot_row]
        pivot = matrix[pivot_row]
        nonzero = [j for j in range(n+2) if pivot[j] != 0]
        for r in range(pivot_row+1, m):
            if matrix[r][col] == 0:
                continue
            factor = matrix[r][col] / pivot[col]
            for j in nonzero:
                matrix[r][j] -= factor*pivot[j]

        if col == target:
            x = pivot[n]/pivot[col]
            y = pivot[n+1]/pivot[col]
            if x.denominator != 1 or y.denominator != 1:
                raise ValueError("Non-integer coordinates")
            return int(x), int(y)

        pivot_row += 1

    raise ValueError("X could not be determined")


def day7(lines) -> tuple[int, int]:
    indices: dict[str, int] = {}

    def add_location(name: str):
        if name not in indices:
            indices[name] = len(indices)

    for line in lines:
        line_arr = line.split()
        add_location(line_arr[0])
        if parse_input(line_arr) == 1:
            add_location(line_arr[4])
        elif parse_input(line_arr) == 2:
            add_location(line_arr[3])
            add_location(line_arr[5])

    matrix = []
    n = len(indices)
    for line in lines:
        line_arr = line.split()
        row = [0]*(n+2)
        if parse_input(line_arr) == 0:
            line_row = indices[line_arr[0]]
            num1, num2 = line_arr[3].split(",")
            row[line_row] = 1
            row[n] = int(num1)
            row[n+1] = int(num2)
        elif parse_input(line_arr) == 1:
            point1 = indices[line_arr[0]]
            point2 = indices[line_arr[4]]
            num1, num2 = line_arr[2].split(",")
            row[point1] += 1
            row[point2] -= 1
            row[n] = int(num1)
            row[n+1] = int(num2)
        elif parse_input(line_arr) == 2:
            point1 = indices[line_arr[0]]
            point2 = indices[line_arr[3]]
            point3 = indices[line_arr[5]]
            row[point1] += 2
            row[point2] -= 1
            row[point3] -= 1
        matrix.append(row)

    return gaussian(matrix, indices["X"])


if __name__ == "__main__":
    x, y = day7(sys.stdin.read().splitlines())
    print(f"{x},{y}")
