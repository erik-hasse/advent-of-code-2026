from collections.abc import Callable
from itertools import product

from aoc26.helpers import repo_root


def parse(digits: list[str]) -> int:
    return int("".join(digits))


def do(val: int, instruction: str) -> int:
    instruction = instruction.removeprefix("[").removesuffix("]")
    match list(instruction):
        case ["*", *n]:
            return val * parse(n)
        case ["/", *n]:
            return int(val / parse(n))
        case _ if instruction == "oct":
            return int(oct(val)[2:])
        case _ if instruction == "bksp":
            return int(str(val)[:-1]) if val > 9 else 0
        case [*_] if "->" in instruction:
            s, e = instruction.split("->")
            return int(str(val).replace(s, e))
        case _:
            return int(str(val) + instruction)


def safe_do(val: int, instruction: str) -> int:
    new = do(val, instruction)
    return val if new > 9999 else new


def part_1(buttons: str) -> int:
    b = buttons.split(" ")
    avail = set()
    for comb in product(b, repeat=3):
        val = 0
        for p in comb:
            val = do(val, p)
        avail.add(val)
    return sum(avail)


def run(func: Callable[[str], int], file_name: str) -> int:
    return func((repo_root / "inputs" / "day5" / file_name).read_text().strip())


print(run(part_1, "b"))


def part_2(buttons: str) -> int:
    buts = buttons.split(" ")
    visited = set()
    to_visit = {0}
    while to_visit:
        val = to_visit.pop()
        visited.add(val)
        for b in buts:
            new = safe_do(val, b)
            if new in visited:
                continue
            to_visit.add(new)

    return sum(visited)


print(run(part_2, "b"))
