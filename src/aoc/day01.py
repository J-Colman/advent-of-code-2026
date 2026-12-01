import math
from collections import Counter
from pathlib import Path


def parse(text: str) -> list[str]:
    return text.split()


def part1(numbers: list[str]) -> int:
    counts = Counter(numbers)
    top_3 = counts.most_common(3)
    values, _ = zip(*top_3)
    return math.prod(map(int, values))


def main() -> None:
    text = Path("inputs/day01.txt").read_text()
    print("part 1:", part1(parse(text)))


if __name__ == "__main__":
    main()
