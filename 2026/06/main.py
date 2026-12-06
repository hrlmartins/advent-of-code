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


def part2(data: list[str]):
    graph = build_graph(data)
    distance_graph = {}
    target = 2026

    for start in graph:
        distance_graph[start] = bfs_graph(graph, start)

    p1 = (47, 30)
    p2 = (29, 59)
    p3 = (56, 35)

    ## having run print lines on distances between points and 2026 and 1,2,3 between them
    ## I know at least by hand that 2026 seems to be above p1 and below p2
    ## how far right or left is more or less unknown to me.. still without
    ## complicating much just iterate over large values and check for solutions
    p1_to_target = distance_graph[1][target]
    p2_to_target = distance_graph[2][target]
    p3_to_target = distance_graph[3][target]

    solutions = []  ## hoping the input is built for just 1... but just in case

    ## on y I actually know the boundary... but keeping numbers round heh
    for y in range(1, 100):
        for x in range(1, 100):  ## 100 cuz why not... :D
            possible_p1_dist = abs(y - p1[0]) + abs(x - p1[1])
            possible_p2_dist = abs(y - p2[0]) + abs(x - p2[1])
            possible_p3_dist = abs(y - p3[0]) + abs(x - p3[1])

            if (
                possible_p1_dist == p1_to_target
                and possible_p2_dist == p2_to_target
                and possible_p3_dist == p3_to_target
            ):
                solutions.append((y, x))

    ### this does not work in general as it may have multiple solutions
    ### was too much into deep in  this solution to go back... probably better to just build
    ### partial graph and rotate until match the provided coordinates...
    ### may try to build that later...

    return solutions


def main() -> None:
    data = parse_input(sys.stdin.read())
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
