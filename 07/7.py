#!/usr/bin/env python3

# https://adventofcode.com/2026/day/7 - "Lava Flows"
# Author: Greg Hamerly

import fractions
import sys

def build_graph(data):
    graph = {}
    for u in data:
        if u.name not in graph:
            graph[u.name] = []
        graph[u.name].append(u)

       # this code introduces loops, which cause my (poorly written, janky) DFS
       # to recurse infinitely... and it's probably not the right approach to
       # use DFS for part 2 anyway
       #for v in u.other_relations():
       #    if v.name not in graph:
       #        graph[v.name] = []
       #    graph[v.name].append(v)
    return graph

def part1(data):
    graph = build_graph(data)
    for v in graph['SHOVEL']:
        x, y = v.get_position(graph)
        if x == int(x): x = int(x)
        if y == int(y): y = int(y)
        return f'{x},{y}'

def part2(data):
    # The approach for part1 does not work for part 2. The dependencies are not
    # resolved by going to base cases; in particular the first issue we run into
    # is that "KPW" has no explicit definition. All we know about it is the
    # following two facts:
    #   SNQJW is -58,-147 from KPW
    #   SCD is -58,-147 from KPW
    # Further, some points are defined by multiple constraints. So building the
    # graph in the way I did in part 1 will lose those additional constraints.
    #
    # Additionally, the relationships are bidirectional. X being <offset> from Y
    # also means that Y is <offset> from X.
    #
    # I believe this should approached as solving a set of linear equations,
    # since we have constraints that are all equalities such as:
    #
    #       p1 = <location>
    #       p2 = (p3 + p4) / 2
    #       p3 = p5 + <offset>
    #       p3 = (p4 + p6) / 2
    #
    # As a first step, I guess I can use the relationships to build a set of
    # equations. But I've run out of steam as of writing this.

#    graph = build_graph(data)
#
#    locs = set()
#    for v in graph['X']:
#        p = v.get_position(graph)
#        if p is None:
#            continue
#        x, y = p
#        if x == int(x): x = int(x)
#        if y == int(y): y = int(y)
#        locs.add((x, y))
#
#    assert len(locs) == 1
#    x, y = list(locs)[0]
#    return f'{x},{y}'

    pass

class Base:
    def __init__(self, name):
        self.name = name
        self.cache = None
        self.computing = False

    def get_position(self, graph):
        if self.cache is None:
            if self.computing:
                return None
            print('computing cache for', self.name, file=sys.stderr)
            self.computing = True
            self.cache = self._get_position(graph)
        return self.cache

    def other_relations(self):
        assert False

class Point(Base):
    def __init__(self, name, x, y):
        super().__init__(name)
        self.x = x
        self.y = y

    def _get_position(self, graph):
        print(f'for {self.name}: base case', file=sys.stderr)
        return (self.x, self.y)

    def other_relations(self):
        return
        yield

class Between(Base):
    def __init__(self, name, a, b):
        super().__init__(name)
        self.a = a
        self.b = b

    def _get_position(self, graph):
        print(f'for {self.name}: between {self.a} and {self.b}', file=sys.stderr)
        locs = set()

        for a in graph[self.a]:
            p = a.get_position(graph)
            if p is None:
                continue
            ax, ay = p
            for b in graph[self.b]:
                p = b.get_position(graph)
                if p is None:
                    continue
                bx, by = p
                locs.add((fractions.Fraction(ax + bx, 2), fractions.Fraction(ay + by, 2)))

        assert len(locs) == 1
        return list(locs)[0]

    def other_relations(self):
        yield TwiceFrom(self.b, self.a, self.name)
        yield TwiceFrom(self.a, self.b, self.name)

class TwiceFrom(Base):
    # meaning: orientation is (a, b, self) -- b is halfway between a and self
    def __init__(self, name, a, b):
        super().__init__(name)
        self.a = a
        self.b = b

    def _get_position(self, graph):
        print(f'for {self.name}: twice from {self.a} and {self.b}', file=sys.stderr)
        locs = set()
        for a in graph[self.a]:
            p = a.get_position(graph)
            if p is None:
                continue
            ax, ay = p
            for b in graph[self.b]:
                p = b.get_position(graph)
                if p is None:
                    continue
                bx, by = p
                locs.add(((bx - ax) * 2 + ax, (by - ay) * 2 + ay))
        assert len(locs) == 1, locs
        return list(locs)[0]

    def other_relations(self):
        pass

class Offset(Base):
    def __init__(self, name, dx, dy, from_node):
        super().__init__(name)
        self.dx = dx
        self.dy = dy
        self.from_node = from_node

    def _get_position(self, graph):
        print(f'for {self.name}: offset from {self.from_node}', file=sys.stderr)

        locs = set()
        for v in graph[self.from_node]:
            locs.add(v.get_position(graph))
        assert len(locs) == 1, locs

        x, y = list(locs)[0]

        return (x + self.dx, y + self.dy)

    def other_relations(self):
        yield Offset(self.from_node, -self.dx, -self.dy, self.name)

def mogrify(line):
    tokens = line.split()

    if ' is at ' in line:
        x, y = map(int, tokens[-1].split(','))
        return Point(tokens[0], x, y)

    if ' is between ' in line:
        return Between(tokens[0], tokens[3], tokens[5])

    assert ' from ' in line, line

    dx, dy = map(int, tokens[2].split(','))
    return Offset(tokens[0], dx, dy, tokens[-1])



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
