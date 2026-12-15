#!/usr/bin/python3
# Advent of Code 2026 - Day 10, Part 2
# Benedikt Otto
#
import itertools
import math
import heapq

# INPUT_FILE = '../examples/example_10.txt'
INPUT_FILE = '../inputs/input_10.txt'

# In addition of Points (xy-coords), we now also have MultiPoints (tuples of Points),
# which represent the combined state of all robots in a region.
Point = tuple[int, int]
MultiPoint = tuple[Point,...]
Graph = dict[Point, set[Point]]

# For multi-points the edges correspond to the global movement in any of the four directions 'U', 'D', 'L', 'R'.
MultiPointEdge = tuple[str, MultiPoint]


class PriorityQueue:
    """Priority Queue implementation as in https://docs.python.org/3/library/heapq.html."""
    def __init__(self):
        self.heap = []                         # list of entries arranged in a heap
        self.entry_finder = {}                 # mapping of items to entries
        self.REMOVED = '<removed-task>'        # placeholder for a removed task
        self.counter = itertools.count()  # unique sequence count

    def __len__(self):
        return len(self.entry_finder)

    def __contains__(self, item):
        return item in self.entry_finder

    def add(self, item, priority=0):
        """Add a new item or update the priority of an existing item."""
        if item in self.entry_finder:
            self.remove(item)
        count = next(self.counter)
        entry = [priority, count, item]
        self.entry_finder[item] = entry
        heapq.heappush(self.heap, entry)

    def remove(self, item):
        """Mark an existing task as REMOVED. Raises KeyError if not found."""
        entry = self.entry_finder.pop(item)
        entry[-1] = self.REMOVED

    def pop_minimum(self):
        """Remove and return the lowest priority task. Raises KeyError if not found."""
        while self.heap:
            priority, count, item = heapq.heappop(self.heap)
            if item is not self.REMOVED:
                del self.entry_finder[item]
                return item, priority
        raise KeyError('pop from an empty priority queue')


def parse_input(file_name: str) -> list[dict[Point, str]]:
    """Parse input into a list of region dicts."""
    regions = []
    row_num = 0
    region = {}
    with open(file_name) as file:
        for line in file.readlines():
            if line == '\n':
                # Jump to next region.
                regions.append(region)
                region = {}
                row_num = 0
            else:
                for col_num, c in enumerate(line.strip()):
                    region[(row_num, col_num)] = c
                row_num += 1

    # Append final region.
    regions.append(region)
    return regions


def build_mapgraph(region: dict[Point, str]) -> Graph:
    """Builds the map graph out of the given region dict."""
    map_graph = {}
    region_passable = [v for v in region if region[v] != '#']

    for xy in region_passable:
        neighbors = set()
        x, y = xy
        for n in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
            if n in region_passable:
                neighbors.add(n)
        map_graph[xy] = neighbors
    return map_graph


def make_heuristic(shelter_point: Point, map_graph: Graph) -> dict[Point, int]:
    """Returns a dict of all Points in the graph and their shortest distances to the given shelter. Any point
    that does not appear in this dict is unreachable."""
    # DIJKSTRA algorithm with priority queue to calculate the shortest distance for all points.
    non_visited = PriorityQueue()
    non_visited.add(shelter_point, 0)
    dist = {shelter_point: 0}

    while len(non_visited) > 0:
        # Get vertex with minimum distance.
        current, current_dist = non_visited.pop_minimum()

        # Work through all neighbors of current
        for n in map_graph[current]:
            alt = current_dist + 1
            if alt < dist.get(n, math.inf):
                dist[n] = alt
                non_visited.add(n, alt)
    return dist


def move_all(vertex: MultiPoint, direction: str, map_graph: Graph) -> MultiPoint:
    """Returns the multipoint that is obtained when moving all robots at the vertex multipoint
    position in the given direction (UDLR)."""
    new_vertex = []
    for x, y in vertex:
        new_point = x, y
        match direction:
            case 'U':
                new_point = (x-1, y)
            case 'D':
                new_point = (x+1, y)
            case 'L':
                new_point = (x, y-1)
            case 'R':
                new_point = (x, y+1)
            case '_':
                raise Exception(f'Unknown direction: {direction}')

        # Check if the new point is reachable.
        if new_point in map_graph:
            new_vertex.append(new_point)  # Bot can move there.
        else:
            new_vertex.append((x, y))     # Position unchanged because bot walked into a wall.
    return tuple(new_vertex)


def get_edges(vertex: MultiPoint, map_graph: Graph) -> set[MultiPointEdge]:
    """Returns the set of all edges connected to the given vertex."""
    edges = set()
    for direction in 'UDLR':
        new_vertex = move_all(vertex, direction, map_graph)
        if new_vertex != vertex:  # This prevents unnecessary loops.
            edges.add((direction, new_vertex))
    return edges


def a_star(start_vertex: MultiPoint, end_vertex: MultiPoint,
           heuristic: list[dict[Point, int]], map_graph: Graph) -> list[tuple[str, MultiPoint]] | None:
    """Determines the shortest path from start_vertex to end_vertex using the A*-algorithm and the
    given heuristic. If not path exists, it returns None instead."""
    def h(v: MultiPoint):
        # The heuristic for multipoints is the maximum of the heuristic of each point.
        return max([heuristic[i][v[i]] for i in range(len(v))])

    # Prepare the data structures for A-star.
    open_set = PriorityQueue()
    open_set.add(start_vertex, h(start_vertex))
    g_score = {start_vertex: 0}
    prev = {}

    while len(open_set) > 0:
        # Use the vertex with the smallest known f-score.
        current, _ = open_set.pop_minimum()

        if current == end_vertex:
            break  # Shortcut because we only need the shortest distance to end_vertex.

        # Inspect the neighbors and update their scores if they are better.
        for direction, neighbor in get_edges(current, map_graph):
            tentative_g_score = g_score.get(current, math.inf) + 1
            if tentative_g_score < g_score.get(neighbor, math.inf):
                prev[neighbor] = direction, current
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + h(neighbor)
                open_set.add(neighbor, f_score)

    # Walk backwards through prev to find the path.
    shortest_path = [('X', end_vertex)]  # There is no zero-th step.
    v = end_vertex
    while v != start_vertex:
        direction, v = prev[v]
        shortest_path.append((direction, v))
    shortest_path.reverse()
    return shortest_path


if __name__ == '__main__':
    # Parse input into a list of regions.
    input_regions = parse_input(INPUT_FILE)

    # Find the fewest number of simultaneous steps in each region and multiply them.
    total_result = 1
    for r in input_regions[:]:
        # Build the map-graph from the region.
        graph = build_mapgraph(r)
        robot_coordinates = [xy for xy in r if r[xy] == '@']
        shelter_coordinates = [xy for xy in r if r[xy] == 'S']

        # Build multipoints for robots and shelters, and the heuristics.
        robot_multi = []
        shelter_multi = []
        shelter_heuristic = []
        for shelter in shelter_coordinates:
            sh = make_heuristic(shelter, graph)
            shelter_heuristic.append(sh)

            # We need to make sure that the robot robot_multi[idx] can also move to the shelter shelter_multi[idx].
            shelter_multi.append(shelter)
            for robot in robot_coordinates:
                if robot in sh:
                    robot_multi.append(robot)
                    break
        robot_multi = tuple(robot_multi)
        shelter_multi = tuple(shelter_multi)


        # Find the shortest number of common steps.
        path = a_star(robot_multi, shelter_multi, shelter_heuristic, graph)
        if path is not None:
            shortest_step_sequence = ''.join([s for s, _ in path])
            shortest_step_sequence = shortest_step_sequence[:-1]  # last character is the dummy 'X'.
            print(f"Shortest sequence (length {len(shortest_step_sequence)}): {shortest_step_sequence}")
        total_result *= len(shortest_step_sequence)

    print(f'Shortest steps of all regions multiplied together: {total_result}')
