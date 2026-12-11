# fmt: off
# ruff: disable[S102,I001]
from aoc26.helpers import get_input;acc=2026;exec("\n".join([x+" else acc"if"if"in x else x for x in get_input(11,"a").splitlines()]));print(acc)
# ruff: enable[S102,I001]
# fmt: on
