from collections.abc import Callable
from dataclasses import dataclass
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


class Map:
    def __init__(self, data: str):
        self.data = [list(d) for d in data.splitlines()]

    def __getitem__(self, item: tuple[int, int]):
        x, y = item
        assert 0 < x < self.width
        assert 0 < y < self.height
        return self.data[y][x]

    def offset_from(self, x: int, y: int, *offsets: tuple[int, int]) -> list[str]:
        return [self[x + a, y + b] for a, b in offsets]

    @property
    def width(self) -> int:
        return len(self.data[0])

    @property
    def height(self) -> int:
        return len(self.data)

    def __repr__(self) -> str:
        return "\n".join("".join(d) for d in self.data)

    def coordinates_of(self, val: str) -> list[tuple[int, int]]:
        return [
            (x, y) for y, l in enumerate(self.data) for x, v in enumerate(l) if v == val
        ]


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __str__(self) -> str:
        return f"{self.x},{self.y}"

    @classmethod
    def from_str(self, s: str, sep: str = ",") -> Point:
        x, y = s.split(sep)
        return Point(int(x), int(y))

    def __add__(self, other: Point) -> Point:
        return Point(x=self.x + other.x, y=self.y + other.y)

    def __neg__(self):
        return Point(-self.x, -self.y)

    def __sub__(self, other: Point) -> Point:
        return self + -other

    def __floordiv__(self, other: int) -> Point:
        return Point(self.x // other, self.y // other)

    def __rmul__(self, other: int) -> Point:
        return Point(other * self.x, other * self.y)

    def as_tuple(self) -> tuple[int, int]:
        return self.x, self.y
