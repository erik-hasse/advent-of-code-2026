from abc import ABC, abstractmethod
from dataclasses import dataclass

from aoc26.helpers import Point, repo_root


class Rule(ABC):
    @abstractmethod
    def resolve(self, coordinates: dict[str, Point]) -> tuple[str, Point] | None:
        pass


@dataclass
class IsRule(Rule):
    id: str
    point: Point

    def resolve(self, coordinates: dict[str, Point]) -> tuple[str, Point] | None:
        return self.id, self.point


@dataclass
class BetweenRule(Rule):
    midpoint: str
    endpoints: tuple[str, str]

    def resolve(self, coordinates: dict[str, Point]) -> tuple[str, Point] | None:
        e1, e2 = coordinates.get(self.endpoints[0]), coordinates.get(self.endpoints[1])
        m = coordinates.get(self.midpoint)
        if e1 is not None and e2 is not None:
            return self.midpoint, (e1 + e2) // 2
        elif e1 is not None and m is not None:
            return self.endpoints[1], (2 * m - e1)
        elif e2 is not None and m is not None:
            return self.endpoints[0], (2 * m - e2)
        return None


@dataclass
class RelativeRule(Rule):
    from_: str
    to: str
    dist: Point

    def resolve(self, coordinates: dict[str, Point]) -> tuple[str, Point] | None:
        f = coordinates.get(self.from_)
        t = coordinates.get(self.to)
        if f is not None:
            return self.to, f + self.dist
        elif t is not None:
            return self.from_, t - self.dist
        return None


def parse_instruction(inst: str) -> Rule:
    match inst.split():
        case [a, "is", "at", p]:
            return IsRule(id=a, point=Point.from_str(p))
        case [a, "is", d, "from", b]:
            return RelativeRule(from_=b, to=a, dist=Point.from_str(d))
        case [a, "is", "between", s, "and", e]:
            return BetweenRule(midpoint=a, endpoints=(s, e))
    raise RuntimeError


def build_problem(s: str) -> list[Rule]:
    return [parse_instruction(i) for i in s.splitlines()]


def solve(rules: list[Rule], target: str) -> Point:
    coords = {}
    while target not in coords:
        for r in rules:
            resolved = r.resolve(coords)
            if resolved is not None:
                n, c = resolved
                coords[n] = c
                rules.remove(r)
    return coords[target]


def build_and_solve(s: str, target: str) -> Point:
    rules = build_problem(s)
    return solve(rules, target)


print(
    build_and_solve((repo_root / "inputs" / "day7" / "a").read_text(), target="SHOVEL")
)
