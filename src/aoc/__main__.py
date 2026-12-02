import importlib
import time

import click

from aoc.utils.parse import read_input


@click.command()
@click.argument("day", type=click.IntRange(1, 25))
@click.option("--part", type=click.IntRange(1, 2), help="Run only one part.")
def main(day: int, part: int | None) -> None:
    """Run the Advent of Code solution for DAY."""
    module_name = f"aoc.days.day{day:02d}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name != module_name:
            raise  # a broken import inside the day file, not a missing day
        raise click.BadParameter(
            f"no solution for day {day}", param_hint="DAY"
        ) from error

    data = module.parse(read_input(day))

    for p in (1, 2):
        if part in (None, p):
            start = time.perf_counter()
            answer = getattr(module, f"part{p}")(data)
            elapsed = (time.perf_counter() - start) * 1000
            click.echo(f"part {p}: {answer}  ({elapsed:.1f} ms)")


if __name__ == "__main__":
    main()
