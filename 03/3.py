#!/usr/bin/env python3

# https://adventofcode.com/2026/day/3 - "Foggy Forest"
# Author: Greg Hamerly

import sys

def part1(data):
    # count all axis-aligned squares
    locs_per_row = {}
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == '#':
                if i not in locs_per_row:
                    locs_per_row[i] = set()
                locs_per_row[i].add(j)

    ans = 0
    for top in locs_per_row:
        for left in locs_per_row[top]:
            for right in locs_per_row[top]:
                if left < right:
                    side_length = right - left
                    bottom = top + side_length
                    if bottom in locs_per_row \
                            and left in locs_per_row[bottom] \
                            and right in locs_per_row[bottom]:
                                ans += 1

    return ans

def part2(data):
    # count all squares with any rotation
    locs = set()
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == '#':
                locs.add((i, j))

    ans = 0
    # try every pair of points as a potential side
    for a1, a2 in locs:
        for b1, b2 in locs:
            # calculate the vector from a to b
            d1, d2 = b1 - a1, b2 - a2
            if (d1, d2) == (0, 0):
                continue

            # calculate the perpendicular vector
            p1, p2 = -d2, d1

            # check that the other two corners exist
            if (a1 + p1, a2 + p2) in locs \
                    and (a1 + d1 + p1, a2 + d2 + p2) in locs:
                        ans += 1

    # we count 4 times the number of squares, since every side has one chance of
    # being counted as the first (a, b) pair (orientation matters; (a, b) is not
    # the same as (b, a))
    return ans // 4

def mogrify(line):
    return line

def main():
    regular_input = __file__.split('/')[-1][:-len('.py')] + '.in'
    file = regular_input if len(sys.argv) <= 1 else sys.argv[1]
    print(f'using input: {file}')
    with open(file) as f:
        lines = [line.rstrip('\n') for line in f]

    data = list(map(mogrify, lines))

    print('part 1:', part1(data))
    print('part 2:', part2(data))

if __name__ == '__main__':
    main()
