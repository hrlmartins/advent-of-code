# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

from collections import defaultdict
import sys


Point = tuple[int, int]


def parse_input(input_data: str) -> list[str]:
    """Parse stdin into stripped lines."""
    return [line.strip() for line in input_data.strip().splitlines()]


def find_trees(grid: list[str]) -> list[Point]:
    trees: list[Point] = []

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == "#":
                trees.append((x, y))

    return trees


def part1(data: list[str]) -> int:
    trees = find_trees(data)
    by_y = defaultdict(list)
    for x, y in trees:
        by_y[y].append(x)

    points = set(trees)
    count = 0

    for origin_x, origin_y in trees:
        for right_x in by_y[origin_y]:
            if right_x <= origin_x:
                continue  # Skip itself and avoid duplicate squares.

            side = right_x - origin_x
            bottom_y = origin_y + side

            if (origin_x, bottom_y) in points and (
                right_x,
                bottom_y,
            ) in points:
                count += 1

    return count


def part2(data: list[str]) -> int:
    trees = find_trees(data)
    squares = set()
    points = set(trees)

    for t1 in trees:
        for t2 in trees:
            if t1 == t2:
                continue

            t1_x, t1_y = t1
            t2_x, t2_y = t2
            dx = t2_x - t1_x
            dy = t2_y - t1_y

            possible_c1 = (t1_x - dy, t1_y + dx)
            possible_c2 = (t2_x - dy, t2_y + dx)

            if possible_c1 in points and possible_c2 in points:
                squares.add(tuple(sorted((t1, t2, possible_c1, possible_c2))))

    return len(squares)


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
