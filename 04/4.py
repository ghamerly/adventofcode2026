#!/usr/bin/env python3

# https://adventofcode.com/2026/day/4 - "Perilous Pier"
# Author: Greg Hamerly

import sys
import itertools

def fits(pattern, target):
    for i in range(len(target)):
        if pattern[i % len(pattern)] != target[i] and target[i] != '?':
            return False
    return True

def part1(data):
    # the slow, obvious approach
    ans = 0
    for i, line in enumerate(data):
        fitting_pattern = None
        for length in range(1, len(line)):
            for pattern in itertools.product(*[list('roygbv') for _ in range(length)]):
                if fits(pattern, line):
                    fitting_pattern = pattern
                    break
            if fitting_pattern is not None:
                break

        if fitting_pattern is None:
            ans += len(line)
        else:
            ans += len(fitting_pattern)

    return ans

def match_prefix(target, length):
    pattern = target[:length]

    # question has filled-in values for question marks in the pattern (if any).
    # Maps index (of the pattern) to letter
    questions = {}

    for i, t in enumerate(target):
        pindex = i % length
        p = pattern[pindex]

        # if the two are the same (including question marks), or if t can be
        # filled with anything, then they match
        if t == p or t == '?':
            continue

        # if the pattern is undefined (and t != '?', due to the check above)
        if p == '?':
            if pindex in questions:
                # the pattern has a question mark, but it was already chosen to
                # be a particular character due to a previous match
                if questions[pindex] != t:
                    return False
            else:
                # the pattern is forced to be a certain character from now on,
                # in order to match this location
                questions[pindex] = t
            continue

        return False

    return True

def part2(data):
    # treat each prefix of the overall target as a potential pattern
    # try to match the pattern against the rest of the target
    # take the shortest one that matches
    target = ''.join(data)
    for length in range(1, len(target)):
        if match_prefix(target, length):
            return length
    return len(target)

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
