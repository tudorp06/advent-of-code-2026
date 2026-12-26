import sys
from collections import deque


def BFS(adj_list: dict[int, list[int]], start_node: int) -> dict[int, int]:
    distances = {start_node: 0}
    queue = deque([start_node])
    while queue:
        node = queue.popleft()
        for ngb in adj_list[node]:
            if ngb not in distances:
                distances[ngb] = distances[node]+1
                queue.append(ngb)
    return distances


def day6(lines) -> int:
    adj_list: dict[int, list[int]] = {}
    for line in lines:
        before, after = line.split("-", 1)
        before = int(before)
        after = [int(n) for n in after.split(",")]
        if before not in adj_list:
            adj_list[before] = []

        for num in after:
            adj_list[before].append(num)
            if num not in adj_list:
                adj_list[num] = []
            adj_list[num].append(before)

    degree = {}
    for node in adj_list:
        degree[node] = len(adj_list[node])

    corners = []
    for node in degree:
        if degree[node] == 2:
            corners.append(node)

    dict1 = BFS(adj_list, corners[0])
    dict2 = BFS(adj_list, corners[1])
    dict3 = BFS(adj_list, corners[2])
    dict4 = BFS(adj_list, corners[3])

    center = 0
    for k, v in dict1.items():
        if dict2[k] == v and dict3[k] == v and dict4[k] == v:
            center = k

    return center


if __name__ == "__main__":
    print(day6(sys.stdin.read().splitlines()))
