#!/usr/bin/python3
# Advent of Code 2026 - Day 11, Part 2
# Benedikt Otto
#
import re

# INPUT_FILE = '../examples/example_11.txt'
INPUT_FILE = '../inputs/input_11.txt'

INF = float("inf")

# Tuples (a, b) with a < b represent HALF-OPEN intervals of integers. Only the left side (a) is
# included, the other side (b) is not.
#
# (a, b) transform as follows:
#   'acc = acc + val': (a + val, b + val)
#   'acc = val - acc': (val - b, val - a)
#
# The inverse operation is then:
#   'acc = acc + val': (a - val, b - val)
#   'acc = val - acc': (val - b, val - a)
Interval = tuple[int, int]

def parse_input(file_name: str):
    """Parses the input into a list of functions."""
    re_op_plus = re.compile(r'^acc\s=\sacc\s\+\s(-?\d+).*$')
    re_op_minus = re.compile(r'^acc\s=\s(-?\d+)\s-\sacc.*$')
    re_cond_less = re.compile(r'^.*if\sacc\s<\s(-?\d+)$')
    re_cond_more = re.compile(r'^.*if\sacc\s>\s(-?\d+)$')

    program = []
    with (open(file_name) as file):
        for line in file.readlines():
            # Arithmetic instruction.
            if s := re_op_plus.search(line):
                val = int(s[1])

                # (a, b) => (a + val, b + val)
                # Inverse: (a, b) => (a - val, b - val)
                out_low = lambda i, val=val: i[0] - val
                out_high = lambda i, val=val: i[1] - val
                arith = (out_low, out_high)

            elif s := re_op_minus.search(line):
                val = int(s[1])

                # (a, b) => (val - a, val - b)
                # Inverse: (a, b) => (val - b, val - a)
                out_low = lambda i, val=val: val - i[1] + 1
                out_high = lambda i, val=val: val - i[0] + 1
                arith = (out_low, out_high)
            else:
                raise Exception(f"unknown instruction: {line}")

            # Conditional instruction.
            #   (holds_min, holds_max, holds_not_min, holds_not_max)
            if s := re_cond_less.search(line):
                # acc < val
                val = int(s[1])
                cond = (-INF, val, val, INF)

            elif s := re_cond_more.search(line):
                # acc > val
                val = int(s[1])
                cond = (val + 1, INF, -INF, val + 1)
            else:  # No conditional instruction.
                cond = (-INF, INF, 1, 0)

            instruction = (arith, cond)
            program.append(instruction)
    return program


def reverse_intervals(out_intervals: list[Interval], instruction) -> list[Interval]:
    """Given a list of intervals, returns a list of intervals of all the possible values of
    acc that will result in a value in out_intervals."""
    arith, cond = instruction
    arith_low, arith_high = arith
    cond_min, cond_max, cond_n_min, cond_n_max = cond

    in_intervals = []
    for interval in out_intervals:
        a, b = interval

        # Interval where the condition holds.
        x = max(arith_low(interval), cond_min)
        y = min(arith_high(interval), cond_max)
        if x < y:
            in_intervals.append((x, y))

        # Interval where the condition does not hold.
        x = max(a, cond_n_min)
        y = min(b, cond_n_max)
        if x < y:
            in_intervals.append((x, y))

    # Merge intervals if possible.
    compacted = [min(in_intervals)]
    for a, b in sorted(in_intervals):
        if a > compacted[-1][1]:
            compacted.append((a, b))
        compacted[-1] = (compacted[-1][0], max(compacted[-1][1], b))

    return compacted


if __name__ == '__main__':
    # Parse input into a list of functions.
    program = parse_input(INPUT_FILE)

    # Apply the program steps in reverse and find all the intervals.
    program.reverse()
    acc_intervals = [(2026, 2027)]
    for instr in program[:]:
        acc_intervals = reverse_intervals(acc_intervals, instr)

    num_of_location_ids = 0
    for start, end in acc_intervals:
        num_of_location_ids += end - start

    print(f'Number of location ID that produce the item number 2026: {num_of_location_ids}')
