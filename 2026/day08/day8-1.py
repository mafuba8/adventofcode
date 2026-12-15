#!/usr/bin/python3
# Advent of Code 2026 - Day 8, Part 1
# Benedikt Otto
#
import re

# INPUT_FILE = '../examples/example_08.txt'
INPUT_FILE = '../inputs/input_08.txt'


def parse_input(file_name: str) -> tuple[str, int, int]:
    """Parse input into a tuple."""
    # Regexes for parsing the input.
    re_seed = re.compile(r'^Seed:\s([a-z]+)$')
    re_pwstart = re.compile(r'^Password\sstart:\s(\d+)$')
    re_pwlength = re.compile(r'^Password\slength:\s(\d+)$')

    # Obtain the three variables from the input.
    seed = ''
    start_idx = 0
    length = 0
    with open(file_name) as file:
        for line in file.readlines():
            if 'Seed' in line:
                search = re_seed.search(line)
                if search:
                    seed = search.group(1)
            elif 'start' in line:
                search = re_pwstart.search(line)
                if search:
                    start_idx = int(search.group(1))
            elif 'length' in line:
                search = re_pwlength.search(line)
                if search:
                    length = int(search.group(1))

    return seed, start_idx, length


if __name__ == '__main__':
    # Parse input.
    password_seed, password_start, password_length = parse_input(INPUT_FILE)

    # Do the password creation algorithm.
    step = 1
    while len(password_seed) < password_start + password_length:
        # The algorithm assumes the seed is 1-indexed.
        s = password_seed[step - 1:step - 1 + step]
        password_seed += s[::-1]
        step += 1

    # Read the password.
    password = password_seed[password_start - 1 : password_start + password_length - 1]
    print(f'The password is: {password}.')
