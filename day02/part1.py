import sys


def part1(lines):
    color_dict = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    color_str = lines[0]
    curr = 'r'
    total_dis = 0

    for ch in color_str:
        dis = (color_dict[ch] - color_dict[curr]) % 6
        if dis == 0:
            dis = 6
        total_dis += dis
        curr = ch

    return total_dis


if __name__ == "__main__":
    print(part1(sys.stdin.read().splitlines()))
