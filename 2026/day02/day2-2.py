#!/usr/bin/python3
# Advent of Code 2026 - Day 2, Part 2
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_02.txt'
INPUT_FILE = '../inputs/input_02.txt'


def parse_input(file_name: str) -> list[str]:
    """Parse input into a list of characters."""
    with open(file_name) as file:
        line = file.readline().strip()
        program = list(line)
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


def find_longest_instr(prog: list[str], state: str) -> tuple[str, int]:
    """Find the instruction that causes the robot to move the longest distance.
    Returns the instruction and the distance."""
    max_d = 0
    max_instr = state
    for instr in prog:
        d = find_distance(instr, state)
        if d > max_d:
            max_d = d
            max_instr = instr
        if max_d == 6:
            break
    return max_instr, max_d


if __name__ == '__main__':
    # Parse input into a string.
    input_program = parse_input(INPUT_FILE)

    # Build up a new program by repeatedly finding and removing the longest instruction.
    rearranged = []
    total_distance = 0
    cur_state = 'r'
    while len(input_program) > 0:
        instruction, distance = find_longest_instr(input_program, cur_state)
        rearranged.append(instruction)
        input_program   .remove(instruction)
        cur_state = instruction
        total_distance += distance

    print(f'Rearranged program: {''.join(rearranged)}')
    print(f'Maximum distance: {total_distance}')
