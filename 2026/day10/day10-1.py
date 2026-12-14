#!/usr/bin/python3
# Advent of Code 2026 - Day 10, Part 1
# Benedikt Otto
#
import math

# INPUT_FILE = '../examples/example_10.txt'
INPUT_FILE = '../inputs/input_10.txt'

Point = tuple[int, int]
Graph = dict[Point, list[Point]]

def parse_input(file_name: str) -> list[dict[Point, str]]:
    """Parse input into a list of region dicts."""
    regions = []
    region_num = 0
    row_num = 0
    region = {}
    with open(file_name) as file:
        for line in file.readlines():
            if line == '\n':
                # Jump to next region.
                regions.append(region)
                region = {}
                region_num += 1
                row_num = 0
            else:
                for col_num, c in enumerate(line.strip()):
                    region[(row_num, col_num)] = c
                row_num += 1
    # Append final region.
    regions.append(region)
    return regions


def build_graph(region: dict[Point, str]) -> Graph:
    """Builds the graph out of the given region dict."""
    graph = {}
    walkable_tiles = [v for v in region if region[v] != '#']

    for xy in walkable_tiles:
        neighbors = set()
        x, y = xy
        for n in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
            if n in walkable_tiles:
                neighbors.add(n)
        graph[xy] = neighbors

    return graph


def find_shortest_path(start_vertex: Point, end_vertex: Point, graph: Graph) -> list[Point]|None:
    """Determines the shortest path from start_vertex to end_vertex using the DIJKSTRA algorithm.
    If no path exists, it returns None instead."""
    # Prepare dicts.
    non_visited = []
    dist = {}
    prev = {}
    for v in graph:
        dist.setdefault(v, math.inf)
        prev.setdefault(v, None)
        non_visited.append(v)
    dist[start_vertex] = 0

    min_vertex = None
    while len(non_visited) > 0:
        # Get vertex with minimum distance.
        minimum = math.inf
        for v in non_visited:
            if dist[v] < minimum:
                min_vertex = v
                minimum = dist[v]

        if min_vertex == end_vertex:
            break  # Shortcut because we only need the shortest distance to end_vertex.

        if minimum == math.inf:
            break  # Here the remaining vertices are unreachable.

        non_visited.remove(min_vertex)
        # Work through all neighbors of min_vertex.
        for n in graph[min_vertex]:
            alt = dist[min_vertex] + 1
            if alt < dist[n]:
                dist[n] = alt
                prev[n] = min_vertex

    # Here the end_vertex is not reachable.
    if dist[end_vertex] == math.inf:
        return None

    # Walk backwards through prev to find the path.
    shortest_path = [end_vertex]
    v = end_vertex
    while v != start_vertex:
        v = prev[v]
        shortest_path.append(v)
    shortest_path.reverse()
    return shortest_path


# Parse input into a list of regions.
input_regions = parse_input(INPUT_FILE)

# Find the fewest number of steps in each region and multiply them.
total_result = 1
for r in input_regions:
    g = build_graph(r)
    robot_coordinates = [v for v in r if r[v] == '@']
    shelter_coordinates = [v for v in r if r[v] == 'S']

    # Find the shortest number of steps for each robot.
    region_steps = 0
    for robot in robot_coordinates:
        for shelter in shelter_coordinates:
            p = find_shortest_path(robot, shelter, g)

            # Not every robot can get to every shelter.
            if p is not None:
                num_steps = len(p) - 1
                region_steps += num_steps
                print(f'  Robot {robot} can move to {shelter} in {num_steps} steps.')
                break

    total_result = total_result * region_steps
    print(f'Sum of steps in region: {region_steps}')

print(f'All regions multiplied together: {total_result}')
