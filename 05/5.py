#!/usr/bin/env python3

# https://adventofcode.com/2026/day/5 - "Rhythmic Factory"
# Author: Greg Hamerly

import sys

# convert a button description to a function that performs that button's
# operation on a given input
def make_button(b, cap_value=False):

    # strip the leading and trailing square brackets
    b = b[1:-1]

    # first create f, which implements the button operation. It should take an
    # integer and return an integer.
    if b == 'oct':
        f = lambda x: int(f'{x:o}')
    elif b == 'bksp':
        def f(x):
            s = f'{x}'[:-1]
            if not s:
                return 0
            return int(s)
    elif '*' in b:
        m = int(b[1])
        f = lambda x: x * m
    elif '/' in b:
        d = int(b[1])
        f = lambda x: x // d
    elif '->' in b:
        u, v = b.split('->')
        f = lambda x: int(f'{x}'.replace(u, v))
    else:
        a = int(b)
        f = lambda x: int(f'{x}{a}')

    # This function is a shim to help with part 2, which requires not modifying
    # a value that exceeds 9999
    def g(x):
        fx = f(x)
        if cap_value and fx > 9999:
            return x
        return fx

    return g


def part1(data):
    buttons = list(map(make_button, data[0].split(' ')))
    reachable = {0}

    for i in range(3):
        new_reachable = set(reachable)
        for r in reachable:
            for b in buttons:
                new_reachable.add(b(r))
        reachable = new_reachable

    return sum(reachable)

def part2(data):
    # make buttons that cap the value
    f = lambda b: make_button(b, True)
    buttons = list(map(f, data[0].split(' ')))
    old_reachable = set()
    reachable = {0}

    # loop until we cannot reach anything new
    while old_reachable != reachable:
        old_reachable = set(reachable)
        for r in old_reachable:
            for b in buttons:
                reachable.add(b(r))

    return sum(reachable)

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
