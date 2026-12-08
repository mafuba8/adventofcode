#!/usr/bin/python3
# Advent of Code 2026 - Day 8, Part 1
# Benedikt Otto
#
import re

# INPUT_FILE = '../examples/example_08.txt'
INPUT_FILE = '../inputs/input_08.txt'

# Regexes for parsing the input.
re_seed = re.compile(r'^Seed:\s([a-z]+)$')
re_pwstart = re.compile(r'^Password\sstart:\s(\d+)$')
re_pwlength = re.compile(r'^Password\slength:\s(\d+)$')

# Obtain the three variables from the input.
seed = ''
password_start = 0
password_length = 0
with open(INPUT_FILE) as file:
    for line in file.readlines():
        if 'Seed' in line:
            search = re_seed.search(line)
            if search:
                seed = search.group(1)
        elif 'start' in line:
            search = re_pwstart.search(line)
            if search:
                password_start = int(search.group(1))
        elif 'length' in line:
            search = re_pwlength.search(line)
            if search:
                password_length = int(search.group(1))


# Do the password creation algorithm.
step = 1
while len(seed) < password_start + password_length:
    # The algorithm assumes the seed is 1-indexed.
    s = seed[step - 1:step - 1 + step]
    seed += s[::-1]
    step += 1

# Read the password.
password = seed[password_start - 1 : password_start + password_length - 1]
print(f'The password is: {password}.')
