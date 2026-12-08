#!/usr/bin/python3
# Advent of Code 2026 - Day 6, Part 1
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_06.txt'
INPUT_FILE = '../inputs/input_06.txt'

# Parse input into a dict(key=id, val=list[id]).
instruction_manual = {}
with open(INPUT_FILE) as file:
    for line in file.readlines():
        i_id, i_neighbours = line.strip().split('-')
        instruction_manual.setdefault(i_id, i_neighbours.split(','))


# Build a graph as dict(key=id, val={n}).
graph = {}
for i in instruction_manual:
    graph.setdefault(i, set())
    for n in instruction_manual[i]:
        graph.setdefault(n, set())
        graph[n].add(i)
        graph[i].add(n)

# Layer number:
#  > IDs with two neighbors (corners) have layer number 0.
#  > other IDs have a layer number of min(layer of neighbors) + 1.
layer = {i: 0 for i in graph if len(graph[i]) == 2}

# Find the layer of every ID by checking every neighbor of the IDs with known layer.
level = 0
while True:
    changed = False
    for i in [k for k in layer if layer[k] == level]:
        for n in graph[i]:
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
