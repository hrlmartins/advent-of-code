# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from typing import Any


def parse_input(input_data: str) -> list[str]:
    """
    Parse the raw input from stdin into a list of strings.
    """
    return [line.strip() for line in input_data.strip().splitlines()]


def part1(data: list[str]) -> Any:
    # TODO: Implement part 1.
    return None


def part2(data: list[str]) -> Any:
    # TODO: Implement part 2.
    return None


def main() -> None:
    input_data = sys.stdin.read()
    data = parse_input(input_data)
    result1 = part1(data)
    print(f"Part 1: {result1}")
    result2 = part2(data)
    print(f"Part 2: {result2}")


if __name__ == "__main__":
    main()
