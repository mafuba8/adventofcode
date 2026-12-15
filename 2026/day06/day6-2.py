#!/usr/bin/python3
# Advent of Code 2026 - Day 6, Part 2
# Benedikt Otto
#
# The solution works in several steps:
#  1) Turn the input into a graph. Every vertex then has 2-4 edges, while corners always have two.
#  2) Assign a direction 'V' or 'H' to each edge. This assignment is arbitrary, but must be consistent across
#     every edge. (Two edges have the same direction if their vertices don't have a common neighbor).
#  3) Find the coordinate system that fits with alignment points.
#     > each of the 8 orientations can be obtained by assigning (0,0) to one of the 4 corners,
#       and enumerating the vertices, assigning the x-coordinate to either 'H' or 'V'.
#     > for each of the 8 coordinate systems, check if the connecting vectors '1'>'2' and '1'>'3' align.
#     > calculate the translation from our coordinate system to the real coordinates.
#  4) Find the coordinate of the solution_id in our final coordinate system.
#
from itertools import product

# Alignment coordinates and solution_id differ between example and real input.
#INPUT_FILE = '../examples/example_06.txt'
#ALIGN_COORDS = {'1': (11, 20), '2': (10, 22), '3': (12, 20)}
#SOLUTION_ID = '7'

INPUT_FILE = '../inputs/input_06.txt'
ALIGN_COORDS = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
SOLUTION_ID = '2026'

Graph = dict[str, set[str]]

# We need to assign directions to each edge. The assignment is arbitrary, but we need
# to make it consistent across all edges.
directions: dict[tuple[str, str], str] = {}
DIRECTION_H = 'DIRH'  # Direction H ('horizontal')
DIRECTION_V = 'DIRV'  # Direction V ('vertical')


def parse_input(file_name: str) -> dict[str, list[str]]:
    """Parse input into a dict(key=id, val=list[id])."""
    instruction_manual = {}
    with open(file_name) as file:
        for line in file.readlines():
            i_id, i_neighbours = line.strip().split('-')
            instruction_manual.setdefault(i_id, i_neighbours.split(','))
    return instruction_manual


def build_graph(instruction_manual: dict[str, list[str]]) -> Graph:
    # Build a graph as dict(key=id, val={n}).
    graph = {}
    for i in instruction_manual:
        graph.setdefault(i, set())
        for n in instruction_manual[i]:
            graph.setdefault(n, set())
            graph[n].add(i)
            graph[i].add(n)
    return graph


def assign_directions(graph: Graph) -> dict[tuple[str, str], str]:
    # We need to assign directions to each edge. The assignment is arbitrary, but we need
    # to make it consistent across all edges.
    dir_dict: dict[tuple[str, str], str] = {}

    # Pick a corner (2 neighbors) and (arbitrarily) assign different directions to them.
    #   Note: This assignment can change between program executions, depending on how the graph ordered the vertices.
    corner = '0'
    for i in graph:
        if len(graph[i]) == 2:
            corner = i
            cn1, cn2 = [x for x in graph[i]]
            dir_dict[(corner, cn1)] = DIRECTION_H
            dir_dict[(cn1, corner)] = DIRECTION_H
            dir_dict[(corner, cn2)] = DIRECTION_V
            dir_dict[(cn2, corner)] = DIRECTION_V
            break

    # If a vertex has at least one edge with a direction, we can assign a compatible direction
    # to all other edges. This way we can gradually assign a consistent direction to every edge.
    queue = [corner]  # A deque data type would be more efficient here.
    completed = set()
    while len(queue) > 0:
        i = queue.pop()
        if i in completed:
            continue

        # Get a neighbor where the edge already has a direction.
        relative_neighbors = [v for v in graph[i] if dir_dict.get((i, v)) is not None]
        if len(relative_neighbors) == 0:
            queue.insert(0, i)
            continue

        rel_neighbor = relative_neighbors[0]
        rel_direction = dir_dict.get((i, rel_neighbor))
        assert rel_direction is not None

        # Assign a compatible direction to all other neighbors.
        neighbors = [v for v in graph[i]]
        for n in neighbors:
            if dir_dict.get((i, n)) is None:
                if is_same_direction(i, n, rel_neighbor, graph):
                    # Edge i<>n must have direction rel_direction.
                    dir_dict[(i, n)] = rel_direction
                    dir_dict[(n, i)] = rel_direction
                else:
                    # Edge i<>n must have direction opposite_direction(rel_direction).
                    dir_dict[(i, n)] = opposite_direction(rel_direction)
                    dir_dict[(n, i)] = opposite_direction(rel_direction)
            queue.append(n)
        completed.add(i)

    return dir_dict


def is_same_direction(b: str, n1: str, n2: str, graph: Graph) -> bool:
    """Given a base vertex b and two neighbors n1 and n2, checks if
    the edge b->n1 has the same direction as the b->n2 edge."""
    # Find the vertices that are common neighbors of both n1 and n2.
    common_neighbors = graph[n1].intersection(graph[n2])

    # Two edges that start at b have the same direction, if they don't have
    # a common neighbor:    n1 <> b <> n2
    if b in common_neighbors:
        return len(common_neighbors) == 1
    else:
        raise Exception(f"Vertex {n1} or {n2} are not both neighbors of {b}.")


def opposite_direction(direction: str):
    if direction == DIRECTION_H:
        return DIRECTION_V
    elif direction == DIRECTION_V:
        return DIRECTION_H
    else:
        raise Exception(f'Unknown direction: {direction}')


def make_coordinate_system(corner_vertex: str, x_direction: str, graph: Graph) -> dict[tuple[int, int], str]:
    """Creates the coordinate system from the graph if we assign the given corner_vertex the
    coordinates base_coords and take the first coordinate along the given direction.
    """
    # Coordinate system.
    coordinate_system: dict[tuple[int, int], str] = {}

    # Assign each vertex a coordinate by going column-by-column and row-by-row:
    #   1) we assign the corner_vertex the coordinates (0,0).
    #   2) then we keep walking in x_direction and assign the vertices the coordinates (1,0), (2,0), and so on.
    #   3) once we hit a vertex where we can't go on in x_direction, we jump back to top_of_col,
    #      go one step in y_direction, and continue with the next row.
    #
    y_direction = opposite_direction(x_direction)

    x0, y0 = 0, 0
    col_num = y0
    top_of_col = corner_vertex

    while True:
        cursor = top_of_col
        row_num = x0
        while True:
            coordinate_system[(row_num, col_num)] = cursor
            # Find the next vertex in the x_direction.
            neighbors_in_x_direction = [n for n in graph[cursor]
                         if directions.get((cursor, n), None) == x_direction
                         #if get_direction(cursor, n) == x_direction
                         and n not in coordinate_system.values()]
            if len(neighbors_in_x_direction) > 0:
                cursor = neighbors_in_x_direction[0]
            else:
                # Here we are at the end of a row.
                break
            row_num += 1

        # Find the next vertex in the y_direction.
        neighbors_in_y_direction = [n for n in graph[top_of_col]
                     # if get_direction(top_of_col, n) == y_direction
                     if directions.get((top_of_col, n), None) == y_direction
                        and n not in coordinate_system.values()]
        if len(neighbors_in_y_direction) > 0:
            top_of_col = neighbors_in_y_direction[0]
        else:
            # Here we are at the end of a column.
            break
        col_num += 1

    return coordinate_system


def coord_of(vertex: str, coordinate_system: dict[tuple[int, int], str]) -> tuple[int, int]:
    """Obtains the coordinate of the vertex in the given coordinate system."""
    for xy in coordinate_system:
        if coordinate_system[xy] == vertex:
            return xy
    else:
        raise Exception(f"Could not find vertex {vertex} in the coordinate system.")


if __name__ == '__main__':
    # Parse input and build a graph out of it.
    manual = parse_input(INPUT_FILE)
    input_graph = build_graph(manual)

    # Assign directions to each edge.
    directions = assign_directions(input_graph)

    # Now all that is left is to find the coordinate system that actually fits
    # the given coordinates of IDs '1', '2' and '3'. The real coordinates are translated,
    # but their connecting vector is independent of that translation.
    target_vector_12 = (ALIGN_COORDS['2'][0] - ALIGN_COORDS['1'][0],
                        ALIGN_COORDS['2'][1] - ALIGN_COORDS['1'][1])
    target_vector_13 = (ALIGN_COORDS['3'][0] - ALIGN_COORDS['1'][0],
                        ALIGN_COORDS['3'][1] - ALIGN_COORDS['1'][1])

    # There are 8 orientations and thus 8 possible coordinate systems, but we can
    # obtain all of them by starting from all four corners and assigning the x coordinate
    # to either the H direction or the V direction.
    corners = [i for i in input_graph if len(input_graph[i]) == 2]

    # Try out all the coordinate systems and check if in their setting the connecting vectors
    # '1' -> '2' and '1' -> '3' align with the target_vectors.
    coord_system = {}
    for c, d in product(corners, (DIRECTION_H, DIRECTION_V)):
        print(f'Trying coordinate system with (0,0) assigned to the corner {c} and the x_direction to {d}...')
        coord_system = make_coordinate_system(c, d, input_graph)
        c1 = coord_of('1', coord_system)
        c2 = coord_of('2', coord_system)
        c3 = coord_of('3', coord_system)
        v_12 = (c2[0] - c1[0], c2[1] - c1[1])
        v_13 = (c3[0] - c1[0], c3[1] - c1[1])

        if v_12 == target_vector_12 and v_13 == target_vector_13:
            print()
            print(f'  Coordinate system found!')

            # Finally, once we have the right coordinate system, we just need to translate it
            # so that its coordinate for '1' is the same as the real coordinate.
            translation_vector = (ALIGN_COORDS['1'][0] - c1[0], ALIGN_COORDS['1'][1] - c1[1])

            print(f'  Translation vector: {translation_vector}')

            for i in ('1', '2', '3', SOLUTION_ID):
                i_xy = coord_of(i, coord_system)
                print(f'  Coordinate of {i}: {(i_xy[0] + translation_vector[0], i_xy[1] + translation_vector[1])}')
            break
