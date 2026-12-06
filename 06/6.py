#!/usr/bin/env python3

# https://adventofcode.com/2026/day/6 - "Obscured Airfield"
# Author: Greg Hamerly

import math
import sys

def bfs(graph, source):
    frontier = [source]
    dist = {source: 0}
    while frontier:
        new_frontier = []
        for u in frontier:
            for v in graph[u]:
                if v in dist:
                    continue
                new_frontier.append(v)
                dist[v] = dist[u] + 1

        frontier = new_frontier

    return dist

def find_corners(graph):
    ans = []
    for vtx in graph:
        if len(graph[vtx]) == 2:
            ans.append(vtx)
    return ans

def find_central_node(graph, corners):
    equal_dists = set()
    for corner in corners:
        dists = bfs(graph, corner)
        dist_pairs = set(dists.items())
        if not equal_dists:
            equal_dists = dist_pairs
        equal_dists &= dist_pairs

    assert len(equal_dists) == 1

    return list(equal_dists)[0][0]

def build_graph(data):
    graph = {}
    for vtx, connections in data:
        if vtx not in graph:
            graph[vtx] = set()
        graph[vtx].update(connections)
        for c in connections:
            if c not in graph:
                graph[c] = set()
            graph[c].add(vtx)

    return graph

def part1(data):
    # This approach relies on the middle point being the unique equidistant
    # node from all four corners. Which is pretty different than giving each
    # node a coordinate and then asking what is in the middle.
    graph = build_graph(data)
    corners = find_corners(graph)
    return find_central_node(graph, corners)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __sub__(self, p): return Point(self.x - p.x, self.y - p.y)
    def __add__(self, p): return Point(self.x + p.x, self.y + p.y)
    def __mul__(self, z): return Point(self.x * z, self.y * z)
    def __truediv__(self, z): return Point(self.x / z, self.y / z)
    def __repr__(self): return f'({self.x},{self.y})'
    def __lt__(self, p): return self.x < p.x or (self.x == p.x and self.y < p.y)
    def dot(self, p): return self.x * p.x + self.y * p.y
    def norm(self): return math.sqrt(self.dot(self))
    def perp(self): return Point(-self.y, self.x)

def generic_coordinates(graph):
    corners = find_corners(graph)

    previous_light = corners[0]
    coordinates = {previous_light: Point(0, 0)}

    # fill in the "top", picking an arbitrary direction to start
    top_done = False
    while not top_done:
        for next_light in graph[previous_light]:
            if next_light in coordinates:
                continue
            if len(graph[next_light]) in (2, 3):
                if len(graph[next_light]) == 2:
                    top_done = True
                coordinates[next_light] = coordinates[previous_light] + Point(1, 0)
                previous_light = next_light
                break
        else:
            break

    # now fill in the rest, one row at a time
    frontier = list(coordinates)
    while frontier:
        next_frontier = []
        for u in frontier:
            for v in graph[u]:
                if v in coordinates:
                    continue
                next_frontier.append(v)
                coordinates[v] = coordinates[u] + Point(0, 1)
        frontier = next_frontier

    return coordinates

def part2(data):
    graph = build_graph(data)
    found_coordinates = generic_coordinates(graph)

    given_coordinates = {
            1: Point(47,30),
            2: Point(29,59),
            3: Point(56,35)
            }

    # find basis vectors which are perpendicular for both the original
    # coordinate system (that I labeled) and for the given coordinate system
    #
    # Use point 1 as the origin in both coordinate systems. Then create a vector
    # from point 1 to point 2, and another vector that represents the residual
    # (after removing the 1-2 vector) for the vector from 1 to 3.
    f12 = found_coordinates[2] - found_coordinates[1]
    f13 = f12.perp() * (found_coordinates[3] - found_coordinates[1]).dot(f12.perp()) / f12.norm()

    g12 = given_coordinates[2] - given_coordinates[1]
    g13 = g12.perp() * (given_coordinates[3] - given_coordinates[1]).dot(g12.perp()) / g12.norm()

    # when debugging, instead of 2026, test with 2 and 3 to make sure we get
    # exactly the given_coordinates back for those points
    o1 = found_coordinates[2026] - found_coordinates[1]

    # d1 and d2 are the projection lengths along the two basis vectors in the
    # original space
    d1 = o1.dot(f12) / f12.norm()
    d2 = o1.dot(f13) / f13.norm()

    # a1 and a2 are the vectors in the new space, scaled accordingly
    a1 = g12 * d1 / g12.norm()
    a2 = g13 * d2 / g13.norm()

    # we have to add back in the origin in the new space
    ans = a1 + a2 + given_coordinates[1]

    #print(c, ans)

    # make sure we're pretty close to an integral point
    assert abs(ans.x - int(ans.x + 0.5)) < 1e-10, ans
    assert abs(ans.y - int(ans.y + 0.5)) < 1e-10, ans

    # put the answer in a format that adventofcode would (probably?) like better
    return f'{int(ans.x + 0.5)},{int(ans.y + 0.5)}'

def mogrify(line):
    vtx, connections = line.split('-')
    connections = list(map(int, connections.split(',')))
    return (int(vtx), connections)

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
