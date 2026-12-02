# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from collections import Counter

ROBOT_PATH = "roygbv"


def parse_input(input_data: str) -> list[str]:
    """
    Parse the raw input from stdin into a list of strings.
    """
    return [line.strip() for line in input_data.strip().splitlines()]


def find_next(letters: str, letter: str, start: int) -> int:
    for offset in range(1, len(letters) + 1):
        index = (start + offset) % len(letters)
        if letters[index] == letter:
            return index
    return 0


def count_steps(program: str, start: int) -> int:
    total = 0
    for instruction in program:
        new_idx = find_next(ROBOT_PATH, instruction, start)
        total += ((new_idx - start) % len(ROBOT_PATH)) or len(ROBOT_PATH)
        start = new_idx

    return total


def part1(data: list[str]) -> int:
    return count_steps(data[0], 0)


def part2(data: list[str]) -> int:
    counts = Counter(data[0])
    ordered = "".join(letter * counts[letter] for letter in "rvbgyo")
    return count_steps(ordered, 0)


def main() -> None:
    input_data = sys.stdin.read()
    data = parse_input(input_data)
    result1 = part1(data)
    print(f"Part 1: {result1}")
    result2 = part2(data)
    print(f"Part 2: {result2}")


if __name__ == "__main__":
    main()
