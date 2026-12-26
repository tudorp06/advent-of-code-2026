import sys
from collections import deque
from buttons import apply_button, parse_buttons


def BFS(start_node: int, buttons: list[str]):
    viz = set([start_node])
    queue = deque([(start_node, 0)])

    while queue:
        node, depth = queue.popleft()
        for button in buttons:
            ngb = apply_button(node, button)
            if ngb > 9999:
                continue
            if ngb not in viz:
                queue.append((ngb, depth + 1))
                viz.add(ngb)

    return sum(viz)


if __name__ == "__main__":
    print(BFS(0, parse_buttons(sys.stdin.read())))
