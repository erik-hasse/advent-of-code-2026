import heapq
import itertools
from collections import defaultdict
from collections.abc import Callable, Generator, Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

try:
    repo_root = Path(__file__).parent.parent.parent
except NameError:
    repo_root = Path("~/dev/advent-of-code-2026/").expanduser()


def get_input(day: int, file: str) -> str:
    return (repo_root / "inputs" / f"day{day}" / file).read_text()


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


N = (0, -1)
E = (1, 0)
S = (0, 1)
W = (-1, 0)
DIRECTIONS = [N, E, S, W]


class Map[T]:
    def __init__(
        self,
        data: str,
        parser: Callable[[str], T] = str,  # ty: ignore
        repr: Callable[[T], str] = str,
        default: Callable[[], T] = lambda: "",  # ty: ignore
    ):
        self.data = [[parser(v) for v in d] for d in data.strip().splitlines()]
        self._repr = repr
        self._default = default

    def __getitem__(self, item: tuple[int, int] | Point) -> T:
        if isinstance(item, Point):
            item = item.as_tuple()
        x, y = item
        if not self.in_bounds(x, y):
            raise IndexError
        return self.data[y][x]

    def __setitem__(self, key: tuple[int, int] | Point, value: T):
        if isinstance(key, Point):
            key = key.as_tuple()
        x, y = key
        if not self.in_bounds(x, y):
            raise IndexError
        self.data[y][x] = value

    def in_bounds(self, x: int | Point, y: int | None = None) -> bool:
        if isinstance(x, Point):
            x, y = x.as_tuple()
        else:
            assert y is not None
        return (0 <= x < self.width) and (0 <= y < self.height)

    def offset_from(
        self, x: int, y: int, *offsets: tuple[int, int] | Point, strict: bool = True
    ) -> list[T]:
        offset_tuples: list[tuple[int, int]] = [
            o.as_tuple() if isinstance(o, Point) else o for o in offsets
        ]
        return [
            self[i, j]
            for a, b in offset_tuples
            if strict and self.in_bounds(i := x + a, j := y + b)
        ]

    def adjacent(self, x: int, y: int) -> dict[tuple[int, int], T]:
        return {
            (a, b): self[i, j]
            if self.in_bounds(i := x + a, j := y + b)
            else self._default()
            for a, b in DIRECTIONS
        }

    def adjacent_point(self, p: Point) -> dict[Point, T]:
        return {
            d: self[p + d] if self.in_bounds(p + d) else self._default()
            for d in DIRECTIONS_P
        }

    @property
    def width(self) -> int:
        return len(self.data[0])

    @property
    def height(self) -> int:
        return len(self.data)

    def __repr__(self) -> str:
        return "\n".join("".join(self._repr(x) for x in d) for d in self.data)

    def coordinates_of(self, val: T) -> list[tuple[int, int]]:
        return [
            (x, y) for y, l in enumerate(self.data) for x, v in enumerate(l) if v == val
        ]

    def coordinates_of_point(self, val: T) -> list[Point]:
        return [Point(x, y) for x, y in self.coordinates_of(val)]

    def enumerate(self) -> Generator[tuple[tuple[int, int], T]]:
        for j, d in enumerate(self.data):
            for i, v in enumerate(d):
                yield (i, j), v

    def enumerate_point(self) -> Generator[tuple[Point, T]]:
        for (i, j), v in self.enumerate():
            yield Point(i, j), v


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


DIRECTIONS_P = [Point(*d) for d in DIRECTIONS]
NP, EP, SP, WP = (Point(*d) for d in [N, E, S, W])


def reconstruct_path[T](came_from: dict[T, T], current: T) -> list[T]:
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.insert(0, current)
    return path


class PriorityQueue[T]:
    def __init__(self, data: list[tuple[float, T]]):
        self._counter = itertools.count()
        self._queue = []
        self._data = {}
        for score, item in data:
            item_id = next(self._counter)
            heapq.heappush(self._queue, (score, item_id))
            self._data[item_id] = item

    def push(self, score: float, item: T):
        item_id = next(self._counter)
        heapq.heappush(self._queue, (score, item_id))
        self._data[item_id] = item

    def pop(self) -> T:
        _, item_id = heapq.heappop(self._queue)
        return self._data.pop(item_id)

    def __bool__(self) -> bool:
        return len(self._queue) > 0

    def __contains__(self, item: T) -> bool:
        return item in self._data.values()


def a_star[T](
    get_neighbors: Callable[[T], Iterable[T]],
    start: T,
    end: T,
    heuristic: Callable[[T], int],
) -> list[T] | None:
    g_score = defaultdict(lambda: float("inf"))
    g_score[start] = 0

    f_score = defaultdict(lambda: float("inf"))
    f_score[start] = heuristic(start)

    open_set = PriorityQueue([(f_score[start], start)])
    came_from = {}

    while open_set:
        current = open_set.pop()
        if current == end:
            return reconstruct_path(came_from, current)

        for neighbor in get_neighbors(current):
            tentative_g_score = g_score[current] + 1
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + heuristic(neighbor)
                if neighbor not in open_set:
                    open_set.push(f_score[neighbor], neighbor)
    return None
