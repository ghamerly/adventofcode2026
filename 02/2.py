#!/usr/bin/env python3

# https://adventofcode.com/2026/day/2 - "Fulminating Farmland"
# Author: Greg Hamerly

import sys

def part1(data):
    order = 'roygbv'
    def dist(a, b):
        assert a in order
        assert b in order
        if a == b:
            return len(order)
        return (order.index(b) - order.index(a)) % len(order)

    line = 'r' + data[0]
    d = 0
    for i in range(1, len(line)):
        d += dist(line[i-1], line[i])
    return d


def part2(data):
    # we can greedily order r first, then the rest of the letters in reverse
    # order
    order = 'roygbv'
    pref = { c: -order.index(c) for c in order }
    pref['r'] = -100 # r should come first
    line = ''.join(sorted(data[0], key=pref.get))

    return part1([line])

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
