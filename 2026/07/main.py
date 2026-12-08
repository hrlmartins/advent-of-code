# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "sympy>=1.14.0",
# ]
# ///

import sys
from dataclasses import dataclass
from enum import Enum, auto

from sympy import Matrix, linsolve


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


def solve(target, locations):
    known = {}

    for name, command in locations:
        if command.operation == Reference.AT:
            known[name] = command.arguments

    while target not in known:
        previous_count = len(known)
        for name, target_command in locations:
            match target_command:
                case Command(Reference.AT, (int(x), int(y))):
                    known[name] = (x, y)
                case Command(Reference.BETWEEN, (str(first), str(second))):
                    ## name_x = (first_x + second_x) // 2
                    ## name_y = (first_y + second_y) // 2
                    if name in known and first in known and second not in known:
                        ## name_x * 2 - first_x = second_x
                        ## name_y * 2 - first_y = second_y
                        n_x, n_y = known[name]
                        f_x, f_y = known[first]
                        known[second] = (n_x * 2 - f_x, n_y * 2 - f_y)
                    elif name in known and second in known and first not in known:
                        n_x, n_y = known[name]
                        s_x, s_y = known[second]
                        known[first] = (n_x * 2 - s_x, n_y * 2 - s_y)
                    elif name not in known and second in known and first in known:
                        f_x, f_y = known[first]
                        s_x, s_y = known[second]
                        known[name] = ((f_x + s_x) // 2, (f_y + s_y) // 2)
                case Command(Reference.FROM, (str(origin), int(dx), int(dy))):
                    if name in known and origin not in known:
                        n_x, n_y = known[name]
                        known[origin] = (n_x - dx, n_y - dy)
                    if name not in known and origin in known:
                        o_x, o_y = known[origin]
                        known[name] = (o_x + dx, o_y + dy)
                case _:
                    raise ValueError("nothing to see here..")

        if len(known) == previous_count:
            raise ValueError("endless loop")

    return known[target]


def build_variable_columns(statements) -> dict[str, int]:
    names = set()
    for name, command in statements:
        names.add(name)
        for argument in command.arguments:
            if isinstance(argument, str):
                names.add(argument)
    variables = sorted(names)
    columns = {name: index for index, name in enumerate(variables)}
    return columns


def solve_g(target, statements):
    columns = build_variable_columns(statements)
    matrix_x = []
    matrix_y = []

    for axis in (0, 1):
        for name, command in statements:
            row = [0] * (len(columns) + 1)

            if command.operation == Reference.AT:
                x, y = command.arguments
                row[columns[name]] += 1
                row[-1] = x if axis == 0 else y
            elif command.operation == Reference.FROM:
                ## name_x = origin + dx -> name_x - origin_x = dx
                origin, dx, dy = command.arguments
                row[-1] = dx if axis == 0 else dy
                row[columns[origin]] -= 1
                row[columns[name]] += 1
            else:  ## between
                ## equation rewrite = 2xname - first - second = 0
                first, second = command.arguments
                row[-1] = 0
                row[columns[name]] += 2
                row[columns[first]] -= 1
                row[columns[second]] -= 1

            if axis == 0:
                matrix_x.append(row)
            else:
                matrix_y.append(row)

    solutions_x = linsolve(Matrix(matrix_x))
    solutions_y = linsolve(Matrix(matrix_y))
    target_x = next(iter(solutions_x))[columns[target]]
    target_y = next(iter(solutions_y))[columns[target]]
    return (target_x, target_y)


def part1(data: list[str]) -> tuple[int, int]:
    statements = [parse_command(line) for line in data]
    return solve("SHOVEL", statements)


def part2(data: list[str]) -> tuple[int, int]:
    statements = [parse_command(line) for line in data]
    return solve_g("X", statements)


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
