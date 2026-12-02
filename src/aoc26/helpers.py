from collections.abc import Callable
from pathlib import Path
from typing import Literal

repo_root = Path(__file__).parent.parent.parent


def parse_lines[T](data: str, by: Callable[[str], T] = int) -> list[T]:  # ty: ignore
    return [by(d) for d in data.splitlines()]


def runner(
    day, solvers, mode: Literal["files", "lines"] = "files", file: str | None = None
):
    if not isinstance(solvers, list):
        solvers = [solvers]

    for solver in solvers:
        print(solver.__name__)
        if mode == "files":
            files = list((repo_root / "inputs" / f"day{day}").iterdir())
        else:
            assert file is not None
            files = [repo_root / "inputs" / f"day{day}" / file]
        for f in files:
            if len(files) > 1:
                print(f.name)
            if mode == "lines":
                examples = f.read_text().splitlines()
            else:
                examples = [f.read_text()]
            for ex in examples:
                if len(examples) > 1:
                    print(ex[:10] + ("..." if len(ex) > 10 else ""))

                try:
                    print(solver(ex))
                except Exception as e:  # noqa: BLE001
                    print(e)
        print()
