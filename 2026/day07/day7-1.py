#!/usr/bin/python3
# Advent of Code 2026 - Day 7, Part 1
# Benedikt Otto
#
import re

# INPUT_FILE = '../examples/example_07.txt'
INPUT_FILE = '../inputs/input_07.txt'

Point = tuple[int, int]


def parse_input(file_name: str) -> dict[str, tuple[str, ...]]:
    """Parse input into a dict of locations and their instructions."""
    # Regular expressions for parsing the inputs.
    re_at = re.compile(r'^([A-Z]+)\sis\sat\s(\d+),(\d+)$')
    re_from = re.compile(r'^([A-Z]+)\sis\s([+-]\d+),([+-]\d+)\sfrom\s([A-Z]+)$')
    re_between = re.compile(r'^([A-Z]+)\sis\sbetween\s([A-Z]+)\sand\s([A-Z]+)$')

    # Parse input into a dict(key=location, val=instruction).
    location_instructions = {}
    with open(file_name) as file:
        for line in file.readlines():
            if 'at' in line:
                # "A is at 10606,13707"  => {'A': ('at', (10606, 13707))}
                search = re_at.search(line)
                if search:
                    i = ('at', (int(search.group(2)), int(search.group(3))))
                    location_instructions[search.group(1)] = i
            elif 'from' in line:
                # "B is +17,-161 from A" => {'B': ('from', (17, -161, 'A'))}
                search = re_from.search(line)
                if search:
                    i = ('from', (int(search.group(2)), int(search.group(3)), search.group(4)))
                    location_instructions[search.group(1)] = i
            elif 'between' in line:
                # "D is between E and B" => {'D': ('between', ('E', 'B'))}
                search = re_between.search(line)
                if search:
                    i = ('between', (search.group(2), search.group(3)))
                    location_instructions[search.group(1)] = i
    return location_instructions


def find_location(location: str, location_instructions: dict[str, tuple[str, ...]]) -> Point:
    """Returns the coordinates of the given location."""
    if location in location_instructions:
        instruction = location_instructions[location]
        match instruction[0]:
            case 'at':
                x, y = instruction[1]
                return x, y
            case 'from':
                dx, dy, loc = instruction[1]
                xy = find_location(loc, location_instructions)
                return xy[0] + dx, xy[1] + dy
            case 'between':
                loc_1, loc_2 = instruction[1]
                xy_1 = find_location(loc_1, location_instructions)
                xy_2 = find_location(loc_2, location_instructions)
                return (xy_1[0] + xy_2[0]) // 2, (xy_1[1] + xy_2[1]) // 2
    else:
        raise Exception(f'Unknown location: {location}.')


if __name__ == '__main__':
    # Parse input.
    instructions = parse_input(INPUT_FILE)

    print(f'The coordinates of the SHOVEL are at {find_location("SHOVEL", instructions)}.')
