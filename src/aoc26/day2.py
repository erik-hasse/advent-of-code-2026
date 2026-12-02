from aoc26.helpers import runner

order = "oygbvr"


def part_1(instructions):
    upcoming = order
    total_steps = 0
    for s in instructions:
        steps = upcoming.index(s) + 1
        total_steps += steps
        upcoming = upcoming[steps:] + upcoming[:steps]
    return total_steps


runner(2, part_1, "lines", file="a")


def part_2(instructions):
    return part_1(sorted(instructions, key=order.index, reverse=True))


runner(2, part_2, "lines", file="b")
