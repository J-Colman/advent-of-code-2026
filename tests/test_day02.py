import pytest

from aoc.days import day02


@pytest.mark.parametrize(
    ("program", "expected"),
    [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)],
)
def test_part1(program, expected):
    assert day02.part1(program) == expected


@pytest.mark.parametrize(
    ("program", "expected"),
    [("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)],
)
def test_part2(program, expected):
    assert day02.part2(program) == expected
