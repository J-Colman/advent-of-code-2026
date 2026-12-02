from pathlib import Path

INPUTS = Path(__file__).resolve().parents[3] / "inputs"


def read_input(day: int) -> str:
    return (INPUTS / f"day{day:02d}.txt").read_text()


def tokens(text: str) -> list[str]:
    return text.split()
