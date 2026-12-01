import math
from collections import Counter
from pathlib import Path


def parse(text: str) -> list[str]:
    return text.split()


def counts_of(numbers: list[str]) -> Counter[str]:
    return Counter(numbers)


def product_of(values) -> int:
    return math.prod(map(int, values))


def part1(numbers: list[str]) -> int:
    counts = counts_of(numbers)
    top_3 = counts.most_common(3)
    values, _ = zip(*top_3)
    return product_of(values)


def part2(numbers: list[str]) -> int:
    counts = counts_of(numbers)
    top_all = counts.most_common()
    least_3 = top_all[-3:]
    values, _ = zip(*least_3)
    return product_of(values)


def main() -> None:
    text = Path("inputs/day01.txt").read_text()
    numbers = parse(text)
    print("part 1:", part1(numbers))
    print("part 2:", part2(numbers))


if __name__ == "__main__":
    main()
