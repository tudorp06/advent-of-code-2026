import sys


def day4(lines):
    total_cost = 0
    for line in lines:
        for k in range(1, len(line)+1):
            valid = True
            pos_dict = {}
            for i, ch in enumerate(line):
                if ch == "?":
                    continue
                slot = i % k
                if slot not in pos_dict:
                    pos_dict[slot] = ch
                elif pos_dict[slot] != ch:
                    valid = False
                    break
            if valid:
                total_cost += k
                break

    return total_cost


if __name__ == "__main__":
    print(day4(sys.stdin.read().splitlines()))
