import functools
import math
from collections import defaultdict

from aoc26.helpers import Map, Point, a_star, get_input

type Graph = dict[Point, set[Point]]


def parse_map(m: Map[str]) -> Graph:
    out = defaultdict(set)
    for p, v in m.enumerate_point():
        if v != "#":
            adjacent_points = m.adjacent_point(p)
            for k, v in adjacent_points.items():
                if v != "#":
                    out[p + k].add(p)
                    out[p].add(p + k)
    return out


def taxicab(start: Point, target: Point) -> int:
    return abs(start.x - target.x) + abs(start.y - target.y)


def solve_region(m: Map[str]) -> int:
    path_lengths = {}
    graph = parse_map(m)
    for s in m.coordinates_of("@"):
        for e in m.coordinates_of("S"):
            start, end = Point(*s), Point(*e)
            path = a_star(
                graph.__getitem__, start, end, functools.partial(taxicab, target=end)
            )
            if path is not None:
                path_lengths[(start, end)] = len(path) - 1

    return sum(path_lengths.values())


def part_1(s: str) -> int:
    maps = [Map(x) for x in s.split("\n\n")]
    return math.prod([solve_region(m) for m in maps])


print(part_1(get_input(10, "b")))
