import sys


def day4_part2(lines):
    final_line = ""
    for line in lines:
        final_line = final_line + line

    for k in range(1, len(final_line)+1):
        valid = True
        pos_dict = {}
        for i, ch in enumerate(final_line):
            if ch == "?":
                continue
            slot = i % k
            if slot not in pos_dict:
                pos_dict[slot] = ch
            elif pos_dict[slot] != ch:
                valid = False
                break
        if valid:
            return k

    return 0


if __name__ == "__main__":
    print(day4_part2(sys.stdin.read().splitlines()))
