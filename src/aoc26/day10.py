# %%
import functools
import math
from collections import defaultdict
from collections.abc import Iterable

from aoc26.helpers import DIRECTIONS_P, Map, Point, a_star, get_input

type Graph = dict[Point, set[Point]]


@functools.cache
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


def get_path_lengths(
    m: Map[str], pairs: Iterable[tuple[Point, Point]] | None = None
) -> dict[tuple[Point, Point], int]:
    path_lengths = {}
    graph = parse_map(m)
    if pairs is None:
        pairs = []
        for start in m.coordinates_of_point("@"):
            for end in m.coordinates_of_point("S"):
                pairs.append((start, end))

    for start, end in pairs:
        path = a_star(
            graph.__getitem__, start, end, functools.partial(taxicab, target=end)
        )
        if path is not None:
            path_lengths[(start, end)] = len(path) - 1

    return path_lengths


def solve_region(m: Map[str]) -> int:
    return sum(get_path_lengths(m).values())


def part_1(s: str) -> int:
    maps = [Map(x) for x in s.split("\n\n")]
    return math.prod([solve_region(m) for m in maps])


# print(part_1(get_input(10, "b")))


@functools.cache
def get_neighbors(points: tuple[Point, ...], m: Map[str]) -> set[tuple[Point, ...]]:
    point_neighbors = {p: m.adjacent_point(p) for p in points}
    return {
        tuple([p + d if point_neighbors[p][d] != "#" else p for p in points])
        for d in DIRECTIONS_P
    }


@functools.cache
def broadcast_heuristic(
    x: tuple[Point, ...], m: Map[str], ends: tuple[Point, ...]
) -> int:
    return max(get_path_lengths(m, zip(x, ends, strict=True)).values())


def solve_region_broadcast(m: Map[str]) -> int:
    print("solving\n", m)
    shelter_pairs = dict(get_path_lengths(m).keys())

    start = tuple(shelter_pairs.keys())
    end = tuple(shelter_pairs[s] for s in start)
    path = a_star(
        functools.partial(get_neighbors, m=m),
        start,
        end,
        heuristic=functools.partial(broadcast_heuristic, m=m, ends=end),
    )
    if path is None:
        raise RuntimeError
    return len(path) - 1


def part_2(s: str) -> int:
    maps = [Map(x) for x in s.split("\n\n")]
    print([solve_region_broadcast(m) for m in maps])
    return math.prod([solve_region_broadcast(m) for m in maps])


print(part_2(get_input(10, "a")))
