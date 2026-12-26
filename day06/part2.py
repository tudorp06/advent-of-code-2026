"""Reconstruction of the corner-distance and orientation approach."""
import sys
from part1 import BFS


def day6_part2(lines, anchors=None, target=2026):
    if anchors is None:
        anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    adj_list = {}
    for line in lines:
        before, after = line.split("-", 1)
        before = int(before)
        adj_list.setdefault(before, [])
        for num in map(int, after.split(",")):
            adj_list[before].append(num)
            adj_list.setdefault(num, []).append(before)

    corners = [node for node in adj_list if len(adj_list[node]) == 2]
    A = corners[0]
    dA = BFS(adj_list, A)
    L = min(dA[c] for c in corners if c != A)
    B = next(c for c in corners if dA[c] == L)
    dB = BFS(adj_list, B)

    positions = {}
    for node in adj_list:
        x = (dA[node] - dB[node] + L) // 2
        y = dA[node] - x
        positions[node] = (x, y)

    for swap_axes in (False, True):
        for sign_x in (-1, 1):
            for sign_y in (-1, 1):
                def orient(point):
                    x, y = point
                    if swap_axes:
                        x, y = y, x
                    return sign_x*x, sign_y*y

                first = next(iter(anchors))
                x1, y1 = orient(positions[first])
                shift_x = anchors[first][0] - x1
                shift_y = anchors[first][1] - y1

                def place(light):
                    x, y = orient(positions[light])
                    return x+shift_x, y+shift_y

                if all(place(light) == coord for light, coord in anchors.items()):
                    return place(target)

    raise ValueError("No matching orientation")


if __name__ == "__main__":
    x, y = day6_part2(sys.stdin.read().splitlines())
    print(f"{x},{y}")
