from collections import defaultdict

from aoc26.helpers import Point, repo_root

type Data = dict[int, set[int]]


def parse(s: str) -> Data:
    d = defaultdict(set)
    for l in s.splitlines():
        node, items = l.split("-")
        for i in items.split(","):
            d[int(node)].add(int(i))
            d[int(i)].add(int(node))
    return d


def find_twos(data: Data) -> list[int]:
    return [n for n, c in data.items() if len(c) == 2]


def find_distances(data: Data, from_p: int) -> dict[int, int]:
    distances = {from_p: 0}
    to_visit = list(data[from_p])
    while to_visit:
        next_p = to_visit.pop(0)
        for p in data[next_p]:
            if p in distances:
                if next_p not in distances:
                    distances[next_p] = distances[p] + 1
                continue
            if p not in to_visit:
                to_visit.append(p)
    return distances


def build_grid(
    first_corner_distances: dict[int, int], second_corner_distances: dict[int, int]
) -> list[list[int]]:
    rows = defaultdict(list)
    for i, dist_1 in first_corner_distances.items():
        dist_2 = second_corner_distances[i]
        rows[dist_1 + dist_2].append(i)
    out = []
    for r in sorted(rows.keys()):
        out.append(sorted(rows[r], key=lambda k: first_corner_distances[k]))
    return out


def prepare_grid(s: str) -> list[list[int]]:
    data = parse(s)
    width = int(len(data) ** 0.5)
    corners = find_twos(data)
    first_corner = corners[0]
    first_corner_distances = find_distances(data, first_corner)
    second_corner = next(p for p in corners if first_corner_distances[p] + 1 == width)
    second_corner_distances = find_distances(data, second_corner)
    return build_grid(first_corner_distances, second_corner_distances)


def part_1(s: str) -> int:
    grid = prepare_grid(s)
    width = len(grid)
    return grid[width // 2][width // 2]


print(part_1((repo_root / "inputs" / "day6" / "a").read_text()))


def position_of(grid: list[list[int]], n: int) -> Point:
    for i, l in enumerate(grid):
        if n in l:
            return Point(l.index(n), i)
    raise RuntimeError


def flip(grid: list[list[int]]) -> list[list[int]]:
    return [[grid[i][j] for i in range(len(grid))] for j in range(len(grid))]


def rotate(grid: list[list[int]]) -> list[list[int]]:
    return [[grid[i][j - 1] for i in range(len(grid))] for j in range(len(grid), 0, -1)]


def part_2(s: str, coordinates: dict[int, Point], goal: int) -> Point:
    grid = prepare_grid(s)
    for f in [lambda x: x, flip]:
        for i in range(4):
            new_grid = grid
            for _ in range(i):
                new_grid = rotate(new_grid)
            new_grid = f(new_grid)

            test_coors = {n: position_of(new_grid, n) for n in range(1, 4)}
            offsets = {n: v - test_coors[n] for n, v in coordinates.items()}
            if len(set(offsets.values())) == 1:
                target_position = position_of(new_grid, goal)
                return target_position + offsets[1]
    raise RuntimeError


print(
    part_2(
        (repo_root / "inputs" / "day6" / "a").read_text(),
        {1: Point(47, 30), 2: Point(29, 59), 3: Point(56, 35)},
        goal=2026,
    )
)
