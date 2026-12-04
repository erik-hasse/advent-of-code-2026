from aoc26.helpers import Map, repo_root


def parse_maps(file_name: str) -> list[str]:
    return (repo_root / "inputs" / "day3" / file_name).read_text().split("\n\n")


def solver(m, condition) -> int:
    map = Map(m)
    locs = set(map.coordinates_of("#"))
    squares = 0
    for x1, y1 in locs:
        for x2, y2 in locs:
            if not condition(x1, y1, x2, y2):
                continue
            x3, y3 = x1 + y1 - y2, y1 + x2 - x1
            x4, y4 = x3 + x2 - x1, y3 + y2 - y1
            if {(x3, y3), (x4, y4)} <= locs:
                squares += 1

    return squares


def part_1(m):
    def condition(x1, y1, x2, y2) -> bool:
        return x1 == x2 and y2 > y1

    return solver(m, condition)


print(part_1(parse_maps("input")[0]))


def part_2(m):
    def condition(x1, y1, x2, y2) -> bool:
        return x1 <= x2 and y2 > y1

    return solver(m, condition)


print(part_2(parse_maps("input")[0]))
