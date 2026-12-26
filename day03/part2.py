import sys


def day3_part2(lines):
    grid = lines
    rows = len(grid)
    cols = len(grid[0])
    trees = set()
    total_rotated = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                trees.add((r, c))

    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) != (r2, c2):
                dr = r2-r1
                dc = c2-c1
                dis_vec = (dc, -dr)
                r3 = r1+dis_vec[0]
                c3 = c1+dis_vec[1]
                r4 = r2+dis_vec[0]
                c4 = c2+dis_vec[1]
                if (r3, c3) in trees and (r4, c4) in trees:
                    total_rotated += 1

    # Each square contributes four directed sides.
    return total_rotated // 4


if __name__ == "__main__":
    print(day3_part2(sys.stdin.read().splitlines()))
