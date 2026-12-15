#!/usr/bin/python3
# Advent of Code 2026 - Day 11, Part 1
# Benedikt Otto
#
import re

# INPUT_FILE = '../examples/example_11.txt'
INPUT_FILE = '../inputs/input_11.txt'


def parse_input(file_name: str):
    """Parse input into a list of instructions. Each instruction is a tuple of two functions,
    cond(int) -> bool and arith(int) -> int."""
    re_op_plus = re.compile(r'^acc\s=\sacc\s\+\s(-?\d+).*$')
    re_op_minus = re.compile(r'^acc\s=\s(-?\d+)\s-\sacc.*$')
    re_cond_less = re.compile(r'^.*if\sacc\s<\s(-?\d+)$')
    re_cond_more = re.compile(r'^.*if\sacc\s>\s(-?\d+)$')

    program = []
    with (open(file_name) as file):
        for line in file.readlines():
            if s := re_op_plus.search(line):
                val = int(s[1])
                arith = lambda n, val=val: n + val
            elif s := re_op_minus.search(line):
                val = int(s[1])
                arith = lambda n, val=val: val - n
            else:
                raise Exception(f"unknown instruction: {line}")

            # (optional) conditional instruction.
            if s := re_cond_less.search(line):
                val = int(s[1])
                cond = lambda n, val=val: n < val
            elif s := re_cond_more.search(line):
                val = int(s[1])
                cond = lambda n, val=val: n > val
            else:  # No conditional instruction.
                cond = lambda n, val=val: True

            instruction = (arith, cond)
            program.append(instruction)
    return program


if __name__ == '__main__':
    # Parse input into a list of instructions.
    program = parse_input(INPUT_FILE)

    acc = 2026
    for f, c in program:
        if c(acc):
            acc = f(acc)

    print(f"The location ID is: {acc}.")
