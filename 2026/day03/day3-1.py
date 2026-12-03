#!/usr/bin/python3
# Advent of Code 2026 - Day 3, Part 1
# Benedikt Otto
#
from itertools import product

# INPUT_FILE = '../examples/example_03d.txt'
INPUT_FILE = '../inputs/input_03.txt'

# Parse input into a set of xy-coords.
trees = set()
with open(INPUT_FILE) as file:
    for x, row in enumerate(file.readlines()):
        for y, c in enumerate(row):
            if c == '#':
                trees.add((x, y))

Point = tuple[int, int]

def is_square(p1: Point, p2: Point) -> bool:
    """Checks if the given two points form a grid-aligned square
     with them as diagonally opposite corners."""
    global trees
    x1, y1 = p1
    x2, y2 = p2
    if x1 != x2 and y1 != y2:
        min_x, max_x = min(x1, x2), max(x1, x2)
        min_y, max_y = min(y1, y2), max(y1, y2)
        return all((
            (max_x - min_x) == (max_y - min_y),
            (min_x, min_y) in trees,
            (min_x, max_y) in trees,
            (max_x, min_y) in trees,
            (max_x, max_y) in trees
        ))
    return False


# Run through all pairs of points and check if they form a square.
rect_count = 0
squares = []
for c1, c2 in product(trees, trees):
    if is_square(c1, c2):
        rect_count += 1

# Every square gets counted four times.
unique_rect_count = rect_count // 4

print(f"Number of unique rectangles: {unique_rect_count}")
