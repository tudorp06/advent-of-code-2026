import re
import sys
from operator import itemgetter

# Paste your puzzle input into the Input tab, then press Run.
lines = sys.stdin.read().splitlines()


def ints(line):
    """Every whole number in a line, minus signs included."""
    return [int(n) for n in re.findall(r"-?\d+", line)]


def part1(lines):
    id_dict = {}
    id_arr = []
    for line in lines:
      if line not in id_dict.keys():
        id_dict[line] = 1
      else:
        id_dict[line]+=1

    for id in id_dict.keys():
      id_arr.append(id)

    sort_arr = sorted(id_arr, key = lambda id: id_dict[id], reverse=True)
    first = int(sort_arr[0])
    second = int(sort_arr[1])
    third = int(sort_arr[2])
    prod = first * second * third

    return prod


print("Part 1:", part1(lines))
