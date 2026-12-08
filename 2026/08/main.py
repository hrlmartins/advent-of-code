# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from math import isqrt


def parse_input(input_data: str) -> list[str]:
    """Parse stdin into stripped lines."""
    return [line.strip() for line in input_data.strip().splitlines()]


def process_input(data):
    seed = data[0].split(":", 1)[1].strip()
    pass_offset = data[1].split(":", 1)[1].strip()
    pass_len = data[2].split(":", 1)[1].strip()

    return (seed, int(pass_offset), int(pass_len))


def part1(data: list[str]) -> str:
    seed, pass_offset, pass_len = process_input(data)

    pwd = seed
    step = 1
    while len(pwd) < (pass_offset + pass_len):
        start = step - 1
        tmp = pwd[start : start + step]
        pwd += tmp[::-1]
        step += 1

    return pwd[pass_offset - 1 : (pass_offset - 1) + pass_len]


def part2(data: list[str]) -> str:
    seed, pass_offset, pass_len = process_input(data)

    pass_offset += 100000000000000
    password = []
    for index in range(pass_offset - 1, pass_offset - 1 + pass_len):
        position = index
        while position >= len(seed):
            ## the indexes and lens are killing me.. index is -1 then length...
            target_length = position + 1
            needed_padding = target_length - len(seed)

            ## from the natural sum formula we want n
            ## so we can expand and solve for n (eventually "formula resolvente")
            rounds_needed_for_pad = (isqrt(1 + 8 * needed_padding) - 1) // 2

            if (
                rounds_needed_for_pad * (rounds_needed_for_pad + 1) // 2
                < needed_padding
            ):
                rounds_needed_for_pad += 1

            n = rounds_needed_for_pad

            ## sum natural n = n(n+1) / 2 -> we want n - 1
            before_n_round_len = len(seed) + (n * (n - 1) // 2)
            offset_in_block = position - before_n_round_len
            ## round n gives you startin position (n-1) until ((n-1) + (n-1)) = 2n - 2
            ## so reversing we start from last to first
            position = (2 * n - 2) - offset_in_block

        password.append(seed[position])

    return "".join(password)


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
