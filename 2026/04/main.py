# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys


def parse_input(input_data: str) -> list[str]:
    """Parse stdin into stripped lines."""
    return [line.strip() for line in input_data.strip().splitlines()]


def part1(data: list[str]) -> int:
    total = 0
    for line in data:
        dists = []
        for f_idx, f_c in enumerate(line):
            for s_idx, s_c in enumerate(line):
                if f_idx >= s_idx or f_c == s_c or f_c == "?" or s_c == "?":
                    ## we skip same idx or same chars since they dont impose restrictions
                    ## also '?' because they don't matter
                    continue
                dists.append(s_idx - f_idx)

        for possible_len in range(1, len(line) + 1):
            if not any(distance % possible_len == 0 for distance in dists):
                total += possible_len
                break

    return total


## TODO REFACTOR THIS LATER XD
def part2(data: list[str]) -> int:
    elves_are_distracted_input = "".join(line for line in data)
    dists = []
    total = 0
    for f_idx, f_c in enumerate(elves_are_distracted_input):
        for s_idx, s_c in enumerate(elves_are_distracted_input):
            if f_idx >= s_idx or f_c == s_c or f_c == "?" or s_c == "?":
                ## we skip same idx or same chars since they dont impose restrictions
                ## also '?' because they don't matter
                continue
            dists.append(s_idx - f_idx)

    for possible_len in range(1, len(elves_are_distracted_input) + 1):
        if not any(distance % possible_len == 0 for distance in dists):
            total += possible_len
            break

    return total


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
