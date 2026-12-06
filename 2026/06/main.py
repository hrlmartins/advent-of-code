# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import sys
from collections import defaultdict, deque


def parse_input(input_data: str) -> list[str]:
    """Parse stdin into stripped lines."""
    return [line.strip() for line in input_data.strip().splitlines()]


def bfs_graph(graph, start) -> dict[int, int]:
    distances = {start: 0}
    to_visit = deque([start])

    while to_visit:
        current = to_visit.popleft()

        for near in graph[current]:
            if near in distances:
                continue

            distances[near] = distances[current] + 1
            to_visit.append(near)

    return distances


def build_graph(data: list[str]) -> dict[int, set[int]]:
    graph = defaultdict(set)

    for line in data:
        source, rest = line.split("-", 1)
        source = int(source)

        for near in rest.split(","):
            near = int(near)
            graph[source].add(near)
            graph[near].add(source)

    return graph


def part1(data: list[str]) -> int:
    graph = build_graph(data)
    distance_graph = {}

    for start in graph:
        distance_graph[start] = bfs_graph(graph, start)

    largest_distances = {
        start: max(distances.values()) for start, distances in distance_graph.items()
    }

    return min(largest_distances, key=lambda node: largest_distances[node])


def part2(data: list[str]) -> int:
    return 0


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
