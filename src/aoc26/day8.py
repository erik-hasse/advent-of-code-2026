import re

from aoc26.helpers import repo_root

regex_template = re.compile(r"""Seed: (\S+)
Password start: (\d+)
Password length: (\d+)""")


def parse(s: str) -> tuple[str, int, int]:
    res = regex_template.search(s)
    if res is None:
        raise RuntimeError
    seed, start, length = res.groups()
    return seed, int(start), int(length)


def solve(pw: str, start: int, length: int) -> str:
    n = 1
    while len(pw) < start + length - 1:
        pw += pw[n - 1 : 2 * n - 1][::-1]
        n += 1
    return pw[start - 1 : start + length - 1]


def part_1(s: str) -> str:
    pw, start, length = parse(s)
    return solve(pw, start, length)


print(part_1((repo_root / "inputs" / "day8" / "a").read_text()))
