#!/usr/bin/python3
# Advent of Code 2026 - Day 8, Part 2
# Benedikt Otto
#
# At each step S >= 1, the algorithm adds exactly S many characters to
# the end of the seed. Thus, the length of the seed is
#    L = len(initial_seed) + ((S * (S-1)) // 2
# by the Gauss sum formula. To be more exact, as each step S >= 1 the algorithm
# appends a (reversed) copy of the slice
#    seed[S-1 : 2*S-1]
# to the end of the seed, thus copying them to the slice
#    seed[L-S+1 : L]
# and so the characters in both slices are the same.
#
# Since L > S, we can reduce the question of what character Z = seed[idx] is by
# looking which character in the lower seed it matches to hereby reducing it
# to a question about a smaller index:
#   1) find the smallest S such that L >= idx
#   2) Z is then in the last slice, k = L-idx-1 away from the end.
#   3) thus Z = seed[idx] = seed[S-1+k] where the new index is smaller than idx.
#
# We can then obtain the solution by recursion.
#

import functools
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


@functools.cache
def find_s(n: int, initial: int) -> int:
    """Finds the smallest S >= 1 so that the equation
      L := initial + (S * (S + 1)) // 2 >= n.
    holds."""
    S = 1
    while True:
        L = initial + (S * (S + 1)) // 2
        if L >= n:
            break
        S += 1
    return S


@functools.cache
def find_character(idx: int, seed: str) -> str:
    """Returns the character at the given index of the expanded seed.
    Note that the idx is assumed to be 0-indexed."""
    # Recursion end.
    if 0 <= idx < len(seed):
        return seed[idx]

    # Obtain S and L as in the top description.
    initial_length = len(seed)
    S = find_s(idx + 1, initial_length)
    L = initial_length + (S * (S + 1)) // 2

    # Offset of idx to the end of the seed.
    k = L - idx - 1

    # The character at seed[idx] is the same as seed[S-1+k].
    return find_character(S - 1 + k, seed)


if __name__ == '__main__':
    # Parse input.
    password_seed, password_start, password_length = parse_input(INPUT_FILE)

    # Adjust the password start.
    password_start += 100_000_000_000_000

    # Find the characters for the password.
    password = ''
    for i in range(password_start, password_start + password_length):
        # Note: the numbers in the input assume 1-indexing.
        password += find_character(i - 1, password_seed)

    print(f'The password is: {password}')
