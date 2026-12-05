# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from dataclasses import dataclass
from enum import Enum, auto
from itertools import product


class Operation(Enum):
    APPEND = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()


@dataclass(frozen=True)
class Command:
    operation: Operation
    arguments: tuple[int | str, ...] = ()


def is_digits(value: str) -> bool:
    return value.isascii() and value.isdecimal()


def parse_command(token: str) -> Command:
    value = token[1:-1]

    if value == "oct":
        return Command(Operation.OCTAL)

    if value == "bksp":
        return Command(Operation.BACKSPACE)

    if is_digits(value):
        return Command(Operation.APPEND, (int(value),))

    if value.startswith(("*", "/")):
        number = value[1:]

        operation = Operation.MULTIPLY if value[0] == "*" else Operation.DIVIDE
        return Command(operation, (int(number),))

    if "->" in value:
        source, target = value.split("->", 1)
        return Command(Operation.REPLACE, (source, target))

    raise ValueError(f"Unknown CommandL {token!r}")  ## shouldn't happen... but... heh


def process_commands(commands, p2=False, acc=0):
    for command in commands:
        match command:
            case Command(Operation.APPEND, (int(number),)):
                tmp = acc * 10 + number
            case Command(Operation.MULTIPLY, (int(number),)):
                tmp = acc * number
            case Command(Operation.DIVIDE, (int(number),)):
                tmp = acc // number
            case Command(Operation.REPLACE, (str(source), str(target))):
                tmp = int(str(acc).replace(source, target))
            case Command(Operation.OCTAL, ()):
                tmp = int(format(acc, "o"))
            case Command(Operation.BACKSPACE, ()):
                return acc // 10
            case _:
                raise ValueError("What happened? :D")
        acc = acc if p2 and len(str(tmp)) > 4 else tmp

    return acc


def parse_input(input_data: str) -> list[str]:
    """Parse stdin into stripped lines."""
    return [line.strip() for line in input_data.strip().splitlines()]


def part1(data: list[str]) -> int:
    available = data[0].split()
    commands = list(map(parse_command, available))
    reached = set()
    for slots in range(1, 4):
        for sequence in product(commands, repeat=slots):
            reached.add(process_commands(sequence))

    return sum(num for num in reached)


def part2(data: list[str]) -> int:
    available = data[0].split()
    commands = list(map(parse_command, available))
    reached = set()
    reached.add(0)

    ## used just a large number to iterate...
    ## what's a better stopping condition??!?!
    for _ in range(1, 100):
        iteration_set = set()
        for val in reached:
            for command in commands:
                iteration_set.add(process_commands([command], True, val))
        reached = iteration_set.copy()

    return sum(num for num in reached)


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
