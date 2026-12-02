from collections.abc import Callable
from pathlib import Path

repo_root = Path(__file__).parent.parent.parent


def parse_lines[T](data: str, by: Callable[[str], T] = int) -> list[T]:  # ty: ignore
    return [by(d) for d in data.splitlines()]


def runner(day, solvers):
    if not isinstance(solvers, list):
        solvers = [solvers]

    for solver in solvers:
        print(solver.__name__)
        for f in (repo_root / "inputs" / f"day{day}").iterdir():
            try:
                print(f"{f.name}:", solver(f.read_text()))
            except Exception as e:  # noqa: BLE001
                print(e)
