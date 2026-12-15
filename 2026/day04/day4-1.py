#!/usr/bin/python3
# Advent of Code 2026 - Day 4, Part 1
# Benedikt Otto
#
# It is not a good sign if I need memoization for the first part, which turned out to be true
# in the second part. The second part thus has a different approach.
import functools

# INPUT_FILE = '../examples/example_04a.txt'
INPUT_FILE = '../inputs/input_04.txt'


def parse_input(file_name: str) -> list[str]:
    """Parse input into a list of strings."""
    barcodes = []
    with open(file_name) as file:
        for line in file.readlines():
            barcodes.append(line.strip())
    return barcodes


def check_sequence(seq: str, code: str) -> bool:
    if len(seq) == 0:
        return False
    for k in range(len(code)):
        if code[k] != '?' and code[k] != seq[k % len(seq)]:
            return False
    return True

@functools.lru_cache(maxsize=1_000_000)
def min_instructions(seq: str, code: str) -> str|None:
    if len(seq) > len(code):
        return None

    # The sequence itself works for the barcode.
    if check_sequence(seq, code):
        return seq

    # If the sequence doesn't work, we need to add more characters from the barcode.
    # We are only adding one extra character, so if the sequence works we know it will be
    # one of the minimal sequences.
    possible_seq = []
    for c in code[len(seq):]:
        if c != '?':
            if check_sequence(seq + c, code):
                return seq + c
            else:
                x = min_instructions(seq + c, code)
                if x is not None:
                    possible_seq.append(x)
        else:
            # Run through all possible options for '?'.
            for o in 'roygbv':
                if check_sequence(seq + o, code):
                    return seq + o
                else:
                    x = min_instructions(seq + o, code)
                    if x is not None:
                        possible_seq.append(x)

    if len(possible_seq) == 0:
        return None
    else:
        # Return the sequence with the shortest length.
        m = min([len(s) for s in possible_seq])
        for s in possible_seq:
            if len(s) == m:
                return s
    return None


if __name__ == '__main__':
    # Parse input into a list of barcodes.
    barcode_list = parse_input(INPUT_FILE)

    # Run through all the barcodes and find minimal sequences for them.
    # Note: Minimal sequences are not necessarily unique, but their length is.
    total_count = 0
    for barcode in barcode_list:
        min_seq = min_instructions('', barcode)

        # 'None' should not be possible here.
        assert min_seq is not None
        min_seq_length = len(min_seq)
        total_count += min_seq_length

        print(f'Barcode {barcode}: One minimal sequence is "{min_seq}" (Length: {min_seq_length}).')

    print(f"Total number of required instructions: {total_count}.")
