#!/usr/bin/python3
# Advent of Code 2026 - Day 2, Part 1
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_02.txt'
INPUT_FILE = '../inputs/input_02.txt'


def parse_input(file_name: str) -> str:
    """Parse input into a string of instructions."""
    with open(file_name) as file:
        program = file.readline().strip()
    return program


def find_distance(instr: str, state: str) -> int:
    """Calculates the distance that the robot travels from the given state
    with the given instruction."""
    next_waypoint = {'r': 'o', 'o': 'y', 'y': 'g', 'g': 'b', 'b': 'v', 'v': 'r'}

    # If instruction is the same as the state, the robot moves one full cycle.
    if instr == state:
        return len(next_waypoint)

    step_count = 0
    while state != instr:
        state = next_waypoint[state]
        step_count += 1
    return step_count


if __name__ == '__main__':
    # Parse input into a string.
    input_program = parse_input(INPUT_FILE)

    # Run through program and add up the distances at each step.
    total_distance = 0
    cur_state = 'r'
    for instruction in input_program:
        distance = find_distance(instruction, cur_state)
        total_distance += distance
        cur_state = instruction

    print(f"Total distance travelled: {total_distance}")
