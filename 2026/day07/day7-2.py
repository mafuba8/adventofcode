#!/usr/bin/python3
# Advent of Code 2026 - Day 7, Part 2
# Benedikt Otto
#
# The target is actually just the location with the name 'X'. However, in order to reach
# this solution, we need to treat the values as real (well, rational) numbers, because some
# of the 'between' instructions stop being integers.
#
# On a side not, I wish that these linear solver puzzles stop showing up, since you need to
# set up a whole linear solver yourself or just trivialize it with Z3...
#
import re
from z3 import *

# INPUT_FILE = '../examples/example_07.txt'
INPUT_FILE = '../inputs/input_07.txt'

# Regular expressions for parsing the inputs.
re_at = re.compile(r'^([A-Z]+)\sis\sat\s(\d+),(\d+)$')
re_from = re.compile(r'^([A-Z]+)\sis\s([+-]\d+),([+-]\d+)\sfrom\s([A-Z]+)$')
re_between = re.compile(r'^([A-Z]+)\sis\sbetween\s([A-Z]+)\sand\s([A-Z]+)$')

# Instructions are now dict(key=location, val=[instructions]).
location_instructions = {}
with open(INPUT_FILE) as file:
    for line in file.readlines():
        if 'at' in line:
            # "A is at x, y"  => {'A': ('at', (x, y))}
            search = re_at.search(line)
            if search:
                A = search.group(1)
                x, y = int(search.group(2)), int(search.group(3))

                # Add A at (x, y).
                location_instructions.setdefault(A, [])
                location_instructions[A].append(
                    ('at', (x, y))
                )
        elif 'from' in line:
            # "B is dx, dy from A" => {'B': ('from', (dx, dy, 'A'))}
            search = re_from.search(line)
            if search:
                A = search.group(1)
                dx, dy = int(search.group(2)), int(search.group(3))
                B = search.group(4)

                # Add from A => B and from B => A.
                location_instructions.setdefault(A, [])
                location_instructions[A].append(
                    ('from', (dx, dy, B))
                )
        elif 'between' in line:
            # "X is between A and B" => {'X': ('between', ('A', 'B'))}
            search = re_between.search(line)
            if search:
                X = search.group(1)
                A, B = search.group(2), search.group(3)

                # Add X = between A, B.
                location_instructions.setdefault(X, [])
                location_instructions[X].append(
                    ('between', (A, B))
                )


# Make a set with all the location names.
location_names = set()
for location in location_instructions:
    for instruction in location_instructions[location]:
        location_names.add(location)
        match instruction[0]:
            case 'at':
                # "A is at x, y"
                pass
            case 'from':
                # "B is dx, dy from A"
                dx, dy, loc = instruction[1]
                location_names.add(loc)
            case 'between':
                # "X is between A and B"
                loc_1, loc_2 = instruction[1]
                location_names.add(loc_1)
                location_names.add(loc_2)


# Create x- and y-variables for each location and store them in a dict.
# Note: Variables need to be Real or else there won't be a solution.
variables = {}
for location in location_names:
    lx = f'{location}_x'
    ly = f'{location}_y'
    vx = Real(f'{location}_x')
    vy = Real(f'{location}_y')
    variables[lx] = vx
    variables[ly] = vy


# Create the Z3 solver object and throw in all the equations.
s = Solver()
for location in location_instructions:
    for instruction in location_instructions[location]:
        location_x = f'{location}_x'
        location_y = f'{location}_y'
        match instruction[0]:
            case 'at':
                x, y = instruction[1]
                s.add(variables[location_x] == x)
                s.add(variables[location_y] == y)

            case 'from':
                dx, dy, loc = instruction[1]
                loc_x, loc_y = f'{loc}_x', f'{loc}_y'
                s.add(variables[location_x] == variables[loc_x] + dx)
                s.add(variables[location_y] == variables[loc_y] + dy)

            case 'between':
                loc1, loc2 = instruction[1]
                loc1_x, loc1_y = f'{loc1}_x', f'{loc1}_y'
                loc2_x, loc2_y = f'{loc2}_x', f'{loc2}_y'
                s.add(2 * variables[location_x] == variables[loc1_x] + variables[loc2_x])
                s.add(2 * variables[location_y] == variables[loc1_y] + variables[loc2_y])


# Find the solution and print it.
if s.check() == sat:
    m = s.model()
    target = 'X'
    tx = m.eval(variables[f'{target}_x'])
    ty = m.eval(variables[f'{target}_y'])
    print(f'The target {target} is at: {tx},{ty}')
