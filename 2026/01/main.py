# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from collections import Counter
from math import prod


def parse_input(input_data: str) -> list[str]:
    """
    Parse the raw input from stdin into a list of strings.
    """
    return [line.strip() for line in input_data.strip().splitlines()]


def to_int_list(l: list[str]) -> list[int]:
    return [int(s) for s in l]


def part1(data: list[str]) -> int:
    numbers = to_int_list(data)
    counts = Counter(numbers)
    return prod(value for value, count in counts.most_common(3))


def part2(data: list[str]) -> int:
    numbers = to_int_list(data)
    counts = Counter(numbers)
    return prod(value for value, count in counts.most_common()[:-4:-1])


def main() -> None:
    input_data = sys.stdin.read()
    data = parse_input(input_data)
    result1 = part1(data)
    print(f"Part 1: {result1}")
    result2 = part2(data)
    print(f"Part 2: {result2}")


if __name__ == "__main__":
    main()
