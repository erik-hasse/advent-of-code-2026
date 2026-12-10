# %%
from copy import deepcopy

from aoc26.helpers import EP, NP, SP, WP, E, Map, N, S, W, get_input


def item_parser(v: str) -> set[str]:
    return {v} if v != "." else TRACES.copy()


def item_repr(v: set[str]) -> str:
    if len(v) == 0:
        return "!"
    if len(v) == 1:
        return next(iter(v))
    return "."


TRACES = set("-|JFL7")
BLOCK = {"#", ""}
DOWN = set("7|F")
RIGHT = set("L-F")
LEFT = set("7-J")
UP = set("J|L")
TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
TRACE_CONNS = {
    "|": [NP, SP],
    "-": [EP, WP],
    "J": [WP, NP],
    "F": [SP, EP],
    "L": [NP, EP],
    "7": [SP, WP],
}


def reduce_item(
    v: set[str], n: set[str], s: set[str], e: set[str], w: set[str]
) -> set[str]:
    out = v.copy()
    if n <= BLOCK | (TRACES - DOWN):
        out -= UP
    if s <= BLOCK | (TRACES - UP):
        out -= DOWN
    if e <= BLOCK | (TRACES - LEFT):
        out -= RIGHT
    if w <= BLOCK | (TRACES - RIGHT):
        out -= LEFT
    if n <= DOWN:
        out &= UP
    if s <= UP:
        out &= DOWN
    if e <= LEFT:
        out &= RIGHT
    if w <= RIGHT:
        out &= LEFT
    return out


def deduce(m: Map[set[str]]) -> None:
    n_unknown = str(m).count("?")
    while True:
        for (i, j), v in m.enumerate():
            if len(v) == 1:
                continue
            adjacent = m.adjacent(i, j)
            m[i, j] = reduce_item(v, adjacent[N], adjacent[S], adjacent[E], adjacent[W])
        new_n_unknown = str(m).count(".")
        if new_n_unknown == n_unknown:
            return
        n_unknown = new_n_unknown


def compute(m: Map[str]) -> int:
    total = 0
    for (i, j), v in m.enumerate():
        total += (1 + 1000 * i + j) * TIMES.get(v, 0)
    return total


def part_1(s: str) -> int:
    m = Map(s, parser=item_parser, default=lambda: {""}, repr=item_repr)
    deduce(m)
    return compute(Map(str(m)))


# print(part_1(get_input(9, "a")))


def find_loop(m: Map[str]) -> int:
    for s, _ in m.enumerate_point():
        visited = set()
        to_visit = {s}
        while to_visit:
            p = to_visit.pop()
            visited.add(p)
            if m[p] not in TRACES:
                continue
            a, b = TRACE_CONNS[m[p]]
            pa, pb = p + a, p + b
            if {pa, pb} <= visited:
                return len(visited)
            if pa not in visited:
                to_visit.add(pa)
            if pb not in visited:
                to_visit.add(pb)
    return 0


def solve(m: Map[set[str]]) -> Map[set[str]] | None:
    deduce(m)
    str_map = Map(str(m))
    rep = str(m)
    target_n = m.height * m.width - rep.count("#")
    loop_size = find_loop(str_map)
    if "!" in str(m) or 0 < loop_size < target_n:
        return None
    if "." not in rep:
        return m if loop_size == target_n else None
    point, v = next((p, v) for p, v in m.enumerate_point() if len(v) > 1)
    for shape in v:
        trial = deepcopy(m)
        trial[point] = {shape}
        if (result := solve(trial)) is not None:
            return result
    return None


def part_2(s: str) -> tuple[Map[str], int]:
    m = Map(s, parser=item_parser, default=lambda: {""}, repr=item_repr)
    deduce(m)
    filled_m = solve(m)
    str_m = Map(str(filled_m))
    return str_m, compute(str_m)


print(part_2(get_input(9, "a")))
