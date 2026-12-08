import math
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


def get_n(i: int) -> int:
    return int((math.sqrt(8 * i + 1) - 1) / 2)


def get_group_start(n: int) -> int:
    return int(n * (n + 1) / 2)


def get_from(i: int) -> int:
    n = get_n(i)
    start = get_group_start(n)
    return 2 * n - (i - start)


def get(seed: str, i: int) -> str:
    if i < len(seed):
        return seed[i]

    return get(seed, get_from(i - len(seed)))


def part_2(s: str, offset: int) -> str:
    pw, start, length = parse(s)
    return "".join(
        get(pw, i) for i in range(offset + start - 1, offset + start + length - 1)
    )


print(part_2((repo_root / "inputs" / "day8" / "a").read_text(), 100000000000000))
