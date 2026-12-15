#!/usr/bin/python3
# Advent of Code 2026 - Day 6, Part 1
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_06.txt'
INPUT_FILE = '../inputs/input_06.txt'

Graph = dict[str, set[str]]


def parse_input(file_name: str) -> dict[str, list[str]]:
    """Parse input into a dict(key=id, val=list[id])."""
    instruction_manual = {}
    with open(file_name) as file:
        for line in file.readlines():
            i_id, i_neighbours = line.strip().split('-')
            instruction_manual.setdefault(i_id, i_neighbours.split(','))
    return instruction_manual


def build_graph(instruction_manual: dict[str, list[str]]) -> Graph:
    # Build a graph as dict(key=id, val={nv}).
    graph = {}
    for i in instruction_manual:
        graph.setdefault(i, set())
        for nv in instruction_manual[i]:
            graph.setdefault(nv, set())
            graph[nv].add(i)
            graph[i].add(nv)
    return graph


if __name__ == '__main__':
    # Parse input and build a graph out of it.
    manual = parse_input(INPUT_FILE)
    input_graph = build_graph(manual)

    # Layer number:
    #  > IDs with two neighbors (corners) have layer number 0.
    #  > other IDs have a layer number of min(layer of neighbors) + 1.
    layer = {i: 0 for i in input_graph if len(input_graph[i]) == 2}

    # Find the layer of every ID by checking every neighbor of the IDs with known layer.
    level = 0
    while True:
        changed = False
        for i in [k for k in layer if layer[k] == level]:
            for n in input_graph[i]:
                if n not in layer:
                    layer[n] = level + 1
                    changed = True
        level += 1
        if not changed:
            break


    # Obtain the ID with the highest layer.
    max_id = ''
    max_layer = 0
    for i in layer:
        if layer[i] > max_layer:
            max_id = i
            max_layer = layer[i]

    print(f'The ID in the middle is "{max_id}" in layer {max_layer}.')
