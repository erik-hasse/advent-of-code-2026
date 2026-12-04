from aoc26.helpers import repo_root


def test_printing(instruction: str, barcode: str) -> bool:
    inst = list(instruction)
    for i, b in enumerate(barcode):
        inst_step = inst[i % len(inst)]
        if inst_step == "?":
            inst[i % len(inst)] = b
        elif b != "?" and inst_step != b:
            return False
    return True


def find_instructions(barcode: str) -> int:
    for i in range(1, len(barcode) + 1):
        if test_printing(barcode[:i], barcode):
            return i
    raise RuntimeError


def part_1(file_name: str) -> int:
    inputs = (repo_root / "inputs" / "day4" / file_name).read_text().splitlines()
    reqs = [find_instructions(i) for i in inputs]
    return sum(reqs)


print(part_1("input"))


def part_2(file_name: str) -> int:
    barcode = (repo_root / "inputs" / "day4" / file_name).read_text().replace("\n", "")
    return find_instructions(barcode)


print(part_2("input"))
