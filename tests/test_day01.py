from aoc.days import day01

EXAMPLE = [
    "57",
    "57",
    "55",
    "57",
    "76",
    "78",
    "57",
    "45",
    "43",
    "78",
    "43",
    "76",
    "43",
    "78",
    "57",
    "45",
    "57",
    "76",
    "43",
    "43",
    "76",
]


def test_part1():
    assert day01.part1(EXAMPLE) == 186276


def test_part2():
    assert day01.part2(EXAMPLE) == 193050
