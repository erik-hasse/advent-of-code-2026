from collections import Counter
from collections.abc import Callable
from functools import reduce

from aoc26.helpers import parse_lines, runner


def solve(input: str, by: Callable[[Counter], list[int]]):
    data = parse_lines(input)
    c = Counter(data)
    return reduce(lambda x, y: x * y, by(c), 1)


def part_1(input: str):
    def by(c: Counter) -> list[int]:
        return [x[0] for x in c.most_common(3)]

    return solve(input, by)


def part_2(input: str):
    def by(c: Counter) -> list[int]:
        return [x[0] for x in c.most_common()[-3:]]

    return solve(input, by)


runner(1, [part_1, part_2])
