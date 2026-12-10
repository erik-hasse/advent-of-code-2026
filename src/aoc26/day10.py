import heapq
import itertools
import math
from collections import defaultdict

from aoc26.helpers import Map, Point, get_input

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


def h(start: Point, target: Point) -> int:
    return abs(start.x - target.x) + abs(start.y - target.y)


def reconstruct_path(came_from: dict[Point, Point], current: Point) -> list[Point]:
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.insert(0, current)
    return path


def a_star(graph: Graph, start: Point, end: Point) -> list[Point] | None:
    g_score = defaultdict(lambda: float("inf"))
    g_score[start] = 0

    f_score = defaultdict(lambda: float("inf"))
    f_score[start] = h(start, end)

    counter = itertools.count()
    open_set = [(f_score[start], next(counter), start)]
    came_from = {}

    while open_set:
        _, _, current = heapq.heappop(open_set)
        if current == end:
            return reconstruct_path(came_from, current)

        for neighbor in graph[current]:
            tentative_g_score = g_score[current] + 1
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + h(neighbor, end)
                if neighbor not in [x[2] for x in open_set]:
                    heapq.heappush(
                        open_set, (f_score[neighbor], next(counter), neighbor)
                    )
    return None


def solve_region(m: Map[str]) -> int:
    path_lengths = {}
    for s in m.coordinates_of("@"):
        for e in m.coordinates_of("S"):
            start, end = Point(*s), Point(*e)
            path = a_star(parse_map(m), start, end)
            if path is not None:
                path_lengths[(start, end)] = len(path) - 1

    return sum(path_lengths.values())


def part_1(s: str) -> int:
    maps = [Map(x) for x in s.split("\n\n")]
    return math.prod([solve_region(m) for m in maps])


print(part_1(get_input(10, "b")))
