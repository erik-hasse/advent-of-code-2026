# %%
from aoc26.helpers import Map, repo_root


def parse_maps(file_name: str) -> list[str]:
    return (repo_root / "inputs" / "day3" / file_name).read_text().split("\n\n")


def offsets(n):
    return [(0, 0), (0, n), (n, 0), (n, n)]


def part_1(m):
    map = Map(m)
    squares = 0
    for i in range(map.width):
        for j in range(map.height):
            max_offset = min(map.width - i - 1, map.height - j - 1)
            avail_offsets = [offsets(k) for k in range(1, max_offset + 1)]
            for o in avail_offsets:
                if all(c == "#" for c in map.offset_from(i, j, *o)):
                    squares += 1

    return squares


print(part_1(parse_maps("input")[0]))
# %%


def unsquare_offsets(a, b):
    return [(0, 0), (a, b), (b, -a), (a + b, b - a)]


def part_2(m):
    # Not working yet!
    map = Map(m)
    squares = 0
    for i in range(map.width):
        for j in range(map.height):
            max_x_offset, max_y_offset = map.width - i - 1, map.height - j - 1
            avail_offsets = [
                unsquare_offsets(a, b)
                for a in range(1, max_x_offset + 1)
                for b in range(1, max_y_offset + 1)
            ]
            for o in avail_offsets:
                try:
                    items = map.offset_from(i, j, *o)
                except AssertionError:
                    print("OOB")
                if all(c == "#" for c in items):
                    squares += 1

    return squares


"""
0,0
0,1

"""
print(parse_maps("b")[0])
print(part_2(parse_maps("b")[0]))
