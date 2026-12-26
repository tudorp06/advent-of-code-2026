import sys


def day3_part1(lines):
    grid = lines
    rows = len(grid)
    cols = len(grid[0])
    total_squares = 0

    for r in range(rows):
        for c in range(cols):
            s_max = min(rows-1-r, cols-1-c)
            for s in range(1, s_max+1):
                check = (grid[r][c] == "#" and grid[r][c+s] == "#"
                         and grid[r+s][c] == "#" and grid[r+s][c+s] == "#")
                if check:
                    total_squares += 1

    return total_squares


if __name__ == "__main__":
    print(day3_part1(sys.stdin.read().splitlines()))
