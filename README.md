# Advent of Code 2026

![CI](https://github.com/J-Colman/advent-of-code-2026/actions/workflows/tests.yml/badge.svg)

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Python.

I'm using it for daily problem-solving practice while keeping the same habits as my other projects: a test for every puzzle, Ruff for formatting and linting, and CI on every push.

## Progress

| Day | Puzzle | Part 1 | Part 2 | Notes |
|-----|--------|:------:|:------:|-------|
| 01 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ⭐ | ⭐ | [Day 01](#day-01--dusty-shed) |

## Running

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python -m aoc.dayN # run a day where N is the day number
uv run pytest # run all tests
```

Puzzle inputs aren't included because the creator asks people not to share them. To run a day save your own input as `inputs/dayN.txt`.

## Notes

### Day 01 — Dusty Shed

**Approach:** I first tried building all the logic myself using a dictionary before finding Python had some pretty suitable existing library functions that made working with lists here easier, so switched over to building with these. Part 2 wasn't much more tricky, I just had to invert how we read the most common values.

**What tripped me up:** Honestly, handling type conversions and nested data types, kept tripping me up. It just required some more careful handling.

**What I learned:** That the Counter objects and associated methods exist! This will come in handy in the future I'm sure.