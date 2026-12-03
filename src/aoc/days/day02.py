ORDER = "roygbv"
INDEX = {colour: i for i, colour in enumerate(ORDER)}


def parse(text: str) -> str:
    return text.strip()


def total_of(program: str) -> int:
    current = INDEX["r"]
    total = 0
    for colour in program:
        total += (INDEX[colour] - current - 1) % 6 + 1
        current = INDEX[colour]
    return total


def part1(program: str) -> int:
    return total_of(program)


def part2(program: str) -> int:
    start = INDEX["r"]
    ordered = sorted(program, key=lambda c: (start - INDEX[c]) % 6)
    return total_of(ordered)
