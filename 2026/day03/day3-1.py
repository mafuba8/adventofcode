#!/usr/bin/python3
# Advent of Code 2026 - Day 3, Part 1
# Benedikt Otto
#
from itertools import product

# INPUT_FILE = '../examples/example_03d.txt'
INPUT_FILE = '../inputs/input_03.txt'

Point = tuple[int, int]


def parse_input(file_name: str) -> set[Point]:
    """Parse input into a set of xy-coords."""
    trees = set()
    with open(file_name) as file:
        for x, row in enumerate(file.readlines()):
            for y, c in enumerate(row):
                if c == '#':
                    trees.add((x, y))
    return trees


def is_square(p1: Point, p2: Point, trees: set[Point]) -> bool:
    """Checks if the given two points form a grid-aligned square
     with them as diagonally opposite corners."""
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


if __name__ == '__main__':
    # Parse input into a set of xy-coords.
    tree_set = parse_input(INPUT_FILE)

    # Run through all pairs of points and check if they form a square.
    rect_count = 0
    squares = []
    for c1, c2 in product(tree_set, tree_set):
        if is_square(c1, c2, tree_set):
            rect_count += 1

    # Every square gets counted four times.
    unique_rect_count = rect_count // 4

    print(f"Number of unique rectangles: {unique_rect_count}")
