#!/usr/bin/python3
# Advent of Code 2026 - Day 12, Part 1
# Benedikt Otto
#
# The input you get is not arbitrary, but so that there is only one valid path from left side to the right side.
# That valid path always starts and end on the "middle point" of the left, resp. right border. This is also true
# at each recursion step.
#
# The idea is then that we gradually replace each 19x19 room map by a single tile. This tile is a mini graph
# of only four corners 'U', 'D', 'L', 'R' that have edge weights corresponding to the shortest path in the room.
#
# In every recursion, we build up a graph out of the room map and the tileset of the previous
# iteration and the weights according to their weights. Then we shrink down that graph into
# a new tile, and put all tiles into a tileset to use for the next depth.
#
import math
import re

# INPUT_FILE = '../examples/example_12.txt'
INPUT_FILE = '../inputs/input_12.txt'

# Schematic: dict(key=room_name, val=Room)
# Room:      dict(key='mun'|'rec', val=Map)
# Map:       dict(key=Point, val=char)
Point = tuple[int, int]
Map = dict[Point, str]
Room = dict[str, Map]
Schematic = dict[str, Room]

# Tiles are 'mini-graphs' with only the four vertices 'U', 'D', 'L', 'R'.
Tile = dict[str, dict[str, int]]
Tileset = dict[str, Tile]

# In a Graph every xy-Point has four vertices, one for each direction in 'UDLR'.
Vertex = tuple[Point, str]
Graph = dict[Vertex, dict[Vertex, int]]


def parse_input(file_name: str) -> Schematic:
    """Parses input into a schematic."""
    re_room = re.compile(r'^Room\s"([A-za-z0-9])":$')

    input_schematic = {}
    with open(file_name) as file:
        room_name = ''
        row_num = 0
        for line in file.readlines():
            if 'Room' in line:
                s = re_room.search(line)
                assert s is not None
                room_name = s.group(1)
                input_schematic[room_name] = {'mun': {}, 'rec': {}}

            elif line == '\n':
                row_num = 0

            else:
                if '.' in line or '#' in line:
                    room = input_schematic[room_name]['mun']
                else:
                    room = input_schematic[room_name]['rec']
                for col_num, c in enumerate(line.strip()):
                    room[(row_num, col_num)] = c
                row_num += 1
    return input_schematic


def graph_from_tileset(room_map: Map, tileset: Tileset) -> Graph:
    """Creates the traversal graph for the room with the given map using the weights from the Tileset."""
    # Each xy-Point on the room_map gives us 4 vertices, one for each direction.
    new_graph = {}
    for xy in room_map:
        for direction in 'UDLR':
            vertex = (xy, direction)
            new_graph[vertex] = {}

    # Add edges according to the tileset.
    for xy in room_map:
        tile = tileset[room_map[xy]]
        for from_dir in 'UDLR':
            for to_dir in 'UDLR':
                edge_length = tile[from_dir].get(to_dir)
                if edge_length is not None:
                    new_graph[(xy, from_dir)][(xy, to_dir)] = edge_length

    # Connect edges between tiles.
    opposite_dir = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
    for xy in room_map:
        x, y = xy
        # Neighbor and the direction xy -> neighbor.
        for n_point, direction in [((x-1, y), 'U'), ((x+1, y), 'D'), ((x, y-1), 'L'), ((x, y+1), 'R')]:
            if n_point in room_map:
                # Build edge (xy, direction) -> (neighbor, opposite_direction) with weight 0.
                n_vertex = (n_point, opposite_dir[direction])
                new_graph[(xy, direction)][n_vertex] = 0

    return new_graph


def a_star(start_vertex: Vertex, end_vertex: Vertex, graph: Graph) -> int | None:
    """Determines the shortest distance between start_vertex and end_vertex using the A* algorithm."""

    def h(v: Vertex):
        """Manhattan distance as heuristic."""
        return abs(end_vertex[0][0] - v[0][0]) + abs(end_vertex[0][1] - v[0][1])

    # Prepare the data structures.
    open_set = {start_vertex}
    g_score = {start_vertex: 0}
    f_score = {start_vertex: h(start_vertex)}

    while len(open_set) > 0:
        # Find the node with the lowest f-score.
        current = start_vertex
        current_f = math.inf
        for vertex in open_set:
            if f_score.get(vertex, math.inf) < current_f:
                current = vertex
                current_f = f_score.get(vertex, math.inf)
        open_set.remove(current)

        if current == end_vertex:
            break

        for neighbor in graph[current]:
            weight = graph[current][neighbor]
            tentative_g_score = g_score.get(current, math.inf) + weight
            if tentative_g_score < g_score.get(neighbor, math.inf):
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + h(neighbor)
                if neighbor not in open_set:
                    open_set.add(neighbor)

    return g_score.get(end_vertex)


def tile_from_graph(graph: Graph) -> Tile:
    """Creates the tile that corresponds to the given graph by reducing it to the four vertices 'U', 'D', 'L', 'R'
     at the 'middle of each border' in the graph. The weights between them are the shortest distances between
     the corresponding nodes."""
    tile = {'U': {}, 'D': {}, 'L': {}, 'R': {}}

    # Indices for the 'middle of each border'.
    x_max = 0
    for p, _ in graph:
        if p[0] > x_max:
            x_max = p[0]
    middle = x_max // 2

    # We assume that the tiles are squares.
    up_vertex = ((0, middle), 'U')
    down_vertex = ((x_max, middle), 'D')
    left_vertex = ((middle, 0), 'L')
    right_vertex = ((middle, x_max), 'R')

    # The weights between the tile vertices are the shortest distances of the corresponding graph vertices.
    for v_from, d_from in {(up_vertex, 'U'), (down_vertex, 'D'), (left_vertex, 'L'), (right_vertex, 'R')}:
        for v_to, d_to in {(up_vertex, 'U'), (down_vertex, 'D'), (left_vertex, 'L'), (right_vertex, 'R')}:
            if v_to != v_from:
                w = a_star(v_from, v_to, graph)
                if w is not None:
                    tile[d_from][d_to] = w

    return tile


if __name__ == '__main__':
    schematic = parse_input(INPUT_FILE)

    tile_set = {}

    # Mundane maps only have the tiles '#' and '.', where the former no edges and the latter has all with weight 1.
    tile_set[0] = {'#': {'U': {}, 'D': {}, 'L': {}, 'R': {}},
                   '.': {'U': {'D': 1, 'L': 1, 'R': 1}, 'D': {'U': 1, 'L': 1, 'R': 1},
                        'L': {'U': 1, 'D': 1, 'R': 1}, 'R': {'U': 1, 'D': 1, 'L': 1}}}

    # Build the rooms at recursion depth 0 using the mundane blueprints.
    tile_set[1] = {}
    for room_name in schematic:
        g = graph_from_tileset(schematic[room_name]['mun'], tile_set[0])
        t = tile_from_graph(g)
        tile_set[1][room_name] = t

    NUM_RECURSIONS = 8
    max_depth = NUM_RECURSIONS + 2
    # The first recursion as counted by the puzzle happen once we have built each room (depth 0)
    # and replaced them in T (depth 1).
    for depth in range(2, max_depth + 1):
        tile_set[depth] = {}
        for room_name in schematic:
            g = graph_from_tileset(schematic[room_name]['rec'], tile_set[depth - 1])
            t = tile_from_graph(g)
            tile_set[depth][room_name] = t

    # The actual distance is one less than the path, because the puzzle starts from the first inner tile.
    print(f'Distance through T from left to right: {tile_set[max_depth]['T']['L']['R'] - 1}')
