#!/usr/bin/env python3

# https://adventofcode.com/2026/day/1 - "Dusty Shed"
# Author: Greg Hamerly

import sys

def solve_general(data, multiplier):
    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1

    sorted_counts = sorted(counts, key=lambda x: multiplier * counts[x])

    return sorted_counts[0] * sorted_counts[1] * sorted_counts[2]

def part1(data):
    return solve_general(data, -1)

def part2(data):
    return solve_general(data, 1)

def mogrify(line):
    return int(line)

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
