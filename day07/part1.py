import sys


def parse_input(coord_array: list[str]) -> int:
    if "at" in coord_array:
        return 0
    if "from" in coord_array:
        return 1
    if "between" in coord_array:
        return 2
    raise ValueError("Unknown instruction")


def day7(lines):
    positions: dict[str, tuple[int, int]] = {}
    while "SHOVEL" not in positions:
        old_count = len(positions)
        for line in lines:
            line_arr = line.split()
            if parse_input(line_arr) == 0:
                point = line_arr[0]
                coords = line_arr[3]
                x, y = coords.split(",")
                x = int(x)
                y = int(y)
                positions[point] = (x, y)
            elif parse_input(line_arr) == 1:
                point1 = line_arr[0]
                coords = line_arr[2]
                point2 = line_arr[4]
                x, y = coords.split(",")
                x = int(x)
                y = int(y)
                if point2 in positions:
                    positions[point1] = (positions[point2][0]+x, positions[point2][1]+y)
            elif parse_input(line_arr) == 2:
                between = line_arr[0]
                point1 = line_arr[3]
                point2 = line_arr[5]
                if point1 in positions and point2 in positions:
                    x1, y1 = positions[point1]
                    x2, y2 = positions[point2]
                    new_coords = (x1+x2)//2, (y1+y2)//2
                    positions[between] = new_coords
        if len(positions) == old_count and "SHOVEL" not in positions:
            raise ValueError("No progress resolving SHOVEL")

    return positions["SHOVEL"]


if __name__ == "__main__":
    x, y = day7(sys.stdin.read().splitlines())
    print(f"{x},{y}")
