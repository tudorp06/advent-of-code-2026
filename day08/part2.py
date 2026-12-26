import sys
from part1 import parse_input


def get_length(seed: int, n: int) -> int:
    return seed + n*(n+1) // 2


def find_step(seed_length: int, pos: int) -> int:
    left = 1
    right = pos

    while left < right:
        mid = (left+right)//2
        if get_length(seed_length, mid) >= pos:
            right = mid
        else:
            left = mid+1

    return left


def find_character(seed: str, pos: int) -> str:
    while pos > len(seed):
        N = find_step(len(seed), pos)
        prev_len = get_length(len(seed), N-1)
        offset = pos - prev_len - 1
        original_pos = 2*N - offset - 1
        pos = original_pos

    return seed[pos-1]


def day8_p2(lines):
    seed, start, length = parse_input(lines)

    passw = ""
    start += 100000000000000

    for pos in range(start, start+length):
        passw += find_character(seed, pos)

    return passw


if __name__ == "__main__":
    print(day8_p2(sys.stdin.read().splitlines()))
