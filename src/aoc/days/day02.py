ORDER = "roygbv"
INDEX = {colour: i for i, colour in enumerate(ORDER)}


def parse(text: str) -> str:
    return text.strip()


def part1(program: str) -> int:
    current = INDEX["r"]
    total = 0
    for colour in program:
        distance = (INDEX[colour] - current - 1) % 6 + 1
        total += distance
        current = INDEX[colour]
    return total
