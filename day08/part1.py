import sys


def reverse_string(s: str) -> str:
    return s[::-1]


def get_segment(s: str, n: int) -> str:
    return s[n-1:2*n-1]


def parse_input(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1])
    length = int(lines[2].split(":")[1])
    return seed, start, length


def day8(lines) -> str:
    seed, start, length = parse_input(lines)
    N = 1
    while len(seed) < start + length - 1:
        new_str = get_segment(seed, N)
        rev_str = reverse_string(new_str)
        seed = seed + rev_str
        N += 1
    return seed[start-1:start+length-1]


if __name__ == "__main__":
    print(day8(sys.stdin.read().splitlines()))
