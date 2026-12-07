# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from enum import Enum, auto
from dataclasses import dataclass


class Reference(Enum):
    AT = auto()
    BETWEEN = auto()
    FROM = auto()


@dataclass(frozen=True)
class Command:
    operation: Reference
    arguments: tuple[int | str, ...] = ()


def parse_input(input_data: str) -> list[str]:
    """Parse stdin into stripped lines."""
    return [line.strip() for line in input_data.strip().splitlines()]


def parse_command(line: str) -> tuple[str, Command]:
    name, description = line.strip().split(" is ", 1)

    if description.startswith("at "):
        x, y = map(int, description.removeprefix("at ").split(","))
        command = Command(Reference.AT, (x, y))

    elif description.startswith("between "):
        first, second = description.removeprefix("between ").split(" and ")
        command = Command(Reference.BETWEEN, (first, second))
    else:
        offset, origin = description.split(" from ")
        dx, dy = map(int, offset.split(","))
        command = Command(Reference.FROM, (origin, dx, dy))

    return name, command


def solve(target, location_map) -> tuple[int, int]:
    target_command = location_map[target]
    match target_command:
        case Command(Reference.AT, (int(x), int(y))):
            result = (x, y)
        case Command(Reference.BETWEEN, (str(first), str(second))):
            first_solve = solve(first, location_map)
            second_solve = solve(second, location_map)
            new_x = (first_solve[0] + second_solve[0]) // 2
            new_y = (first_solve[1] + second_solve[1]) // 2
            result = (new_x, new_y)
        case Command(Reference.FROM, (str(origin), int(dx), int(dy))):
            origin_solve = solve(origin, location_map)
            new_x = origin_solve[0] + dx
            new_y = origin_solve[1] + dy
            result = (new_x, new_y)
        case _:
            raise ValueError("nothing to see here..")

    return result


def part1(data: list[str]) -> tuple[int, int]:
    location_map = {}
    ## there's repeated commands... somehow this one worked :D
    for line in data:
        name, command = parse_command(line)
        location_map[name] = command

    return solve("SHOVEL", location_map)


def part2(data: list[str]) -> tuple[int, int]:
    location_map = []
    statements = [parse_command(line) for line in data]

    known_positions = {}
    for name, command in statements:
        if command.operation == Reference.AT:
            known_positions[name] = command.arguments

    return (0, 0)


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
