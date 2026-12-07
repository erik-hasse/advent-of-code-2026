from abc import ABC, abstractmethod
from dataclasses import dataclass

import sympy

from aoc26.helpers import Point, repo_root


def symbol_for(id: str) -> sympy.Matrix:
    return sympy.Matrix(sympy.symbols(f"{id}:2"))


class Rule(ABC):
    @abstractmethod
    def resolve(self, coordinates: dict[str, Point]) -> tuple[str, Point] | None:
        pass

    @abstractmethod
    def sympy_expr(self) -> sympy.Expr:
        pass


@dataclass
class IsRule(Rule):
    id: str
    point: Point

    def resolve(self, coordinates: dict[str, Point]) -> tuple[str, Point] | None:
        return self.id, self.point

    def sympy_expr(self) -> sympy.Expr:
        return symbol_for(self.id) - sympy.Matrix(self.point.as_tuple())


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

    def sympy_expr(self) -> sympy.Expr:
        return (
            symbol_for(self.endpoints[0])
            + symbol_for(self.endpoints[1])
            - 2 * symbol_for(self.midpoint)
        )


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

    def sympy_expr(self) -> sympy.Expr:
        return (
            symbol_for(self.from_)
            + sympy.Matrix(self.dist.as_tuple())
            - symbol_for(self.to)
        )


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
        to_remove = []
        for r in rules:
            resolved = r.resolve(coords)
            if resolved is not None:
                n, c = resolved
                coords[n] = c
                # don't remove from rules while looping over it
                to_remove.append(r)
        for r in to_remove:
            rules.remove(r)
    return coords[target]


def build_and_solve_1(s: str, target: str) -> Point:
    rules = build_problem(s)
    return solve(rules, target)


def build_and_solve_2(s: str, target: str) -> Point:
    rules = build_problem(s)
    expressions = [e for r in rules for e in r.sympy_expr()]  # ty: ignore[not-iterable]
    symbols = sorted({*e.free_symbols for e in expressions}, key=str)
    (solution,) = sympy.linsolve(expressions, symbols)
    results = dict(zip(symbols, solution, strict=True))
    return Point(
        results[sympy.Symbol(f"{target}0")], results[sympy.Symbol(f"{target}1")]
    )


print(
    build_and_solve_1(
        (repo_root / "inputs" / "day7" / "a").read_text(), target="SHOVEL"
    )
)

print(build_and_solve_2((repo_root / "inputs" / "day7" / "a").read_text(), target="X"))
