import sys


def part2(lines):
    color_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    color_app = {}
    color_str = lines[0]

    for ch in color_str:
        if ch not in color_app:
            color_app[ch] = 1
        else:
            color_app[ch] += 1

    curr = 'r'
    total_distance = 0
    for _ in color_str:
        max_dis = -1
        max_clr = ""
        for clr, app in color_app.items():
            if app != 0:
                dis = (color_dict[clr] - color_dict[curr]) % 6
                if clr == curr:
                    dis = 6
                if dis > max_dis:
                    max_dis = dis
                    max_clr = clr

        total_distance += max_dis
        color_app[max_clr] -= 1
        curr = max_clr

    return total_distance


if __name__ == "__main__":
    print(part2(sys.stdin.read().splitlines()))
