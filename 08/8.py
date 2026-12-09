#!/usr/bin/env python3

# https://adventofcode.com/2026/day/8 - "Word Pass"
# Author: Greg Hamerly

import sys

def part1(data):
    seed = data[0].split()[-1]
    start = int(data[1].split()[-1])
    length = int(data[2].split()[-1])

    s = seed
    i = 0
    while len(s) <= start + length:
        sub = s[i:2*i+1]
        s += sub[::-1]
        i += 1

    start -= 1

    return s[start:start+length]

def which_round(seed_length, position):
    '''For the given position and seed length, determine what the smallest n is
    that satisfies
        seed_length + n(n-1)/2 <= position < seed_length + n(n+1)/2
    using binary search.'''

    assert seed_length <= position

    # background math:
    # seed_length + n(n-1)/2 <= position < seed_length + n(n+1)/2
    # n(n-1)/2 <= position - seed_length < n(n+1)/2
    # n(n-1) <= 2*(position - seed_length) < n(n+1)
    # do a binary search on n; though I'm fairly sure we could solve this in
    # closed form

    low = 1
    high = position
    target = 2 * (position - seed_length)
    while low <= high:
        mid = (low + high) // 2
        a = mid * (mid - 1)
        b = mid * (mid + 1)
        if a <= target < b:
            return mid
        elif target < a:
            high = mid - 1
        elif b <= target:
            low = mid + 1
        else:
            assert False, f'{seed_length=} {position=} {low=} {mid=} {high=} {a=} {target=} {b=}'

    assert False, f'{seed_length=} {position=} {low=} {high=} {target=}'

def find_original(seed_length, position):
    '''Map the given position back into the range [0, seed_length) by repeatedly
    determining where it falls in an earlier range.'''
    while seed_length <= position:
        r = which_round(seed_length, position)
        offset = position - seed_length - r * (r - 1) // 2 # from the beginning of this "round"
        position = 2 * (r - 1) - offset # reverse the sequence

    return position

def part2(data):
    seed = data[0].split()[-1]
    start = int(data[1].split()[-1]) + 100_000_000_000_000
    length = int(data[2].split()[-1])

    ans = []
    for i in range(length):
        ans.append(seed[find_original(len(seed), start + i - 1)])

    return ''.join(ans)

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
