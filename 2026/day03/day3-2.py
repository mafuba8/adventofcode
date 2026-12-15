#!/usr/bin/python3
# Advent of Code 2026 - Day 3, Part 2
# Benedikt Otto
#
# Not the most efficient way to handle squares...
from itertools import combinations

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


def diag_square(p1: Point, p2: Point, p3: Point) -> Point|None:
    """Given three points, calculates the fourth point if they can form a square.
    Otherwise, it returns None."""
    if p1 == p2 or p1 == p3 or p2 == p3:
        return None

    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    # Connecting vectors.
    v12 = (x2 - x1, y2 - y1)
    v13 = (x3 - x1, y3 - y1)

    # The vectors need to have the same length.
    if v12[0] ** 2 + v12[1] ** 2 != v13[0] ** 2 + v13[1] ** 2:
        return None

    # The vectors need to have a right angle.
    if v12[0] * v13[0] + v12[1] * v13[1] != 0:
        return None

    # Calculate the fourth point of the square.
    x4 = x2 + v13[0]
    y4 = y2 + v13[1]
    p4 = (x4, y4)

    # Verify that the fourth point is distinct from the other three.
    if p4 in (p1, p2, p3):
        return None

    return p4


if __name__ == '__main__':
    # Parse input into a set of xy-coords.
    tree_set = parse_input(INPUT_FILE)

    # Run through all triples of points to figure out all the possible squares.
    squares = []
    for c1, c2, c3 in combinations(tree_set, 3):
        # Calculate the fourth point and check if it is one of the trees.
        c4 = diag_square(c1, c2, c3)
        if c4 is not None and c4 in tree_set:
            square = {c1, c2, c3, c4}
            if square not in squares:
                squares.append(square)

    print(f"Number of unique squares: {len(squares)}")
