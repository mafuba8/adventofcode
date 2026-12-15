#!/usr/bin/python3
# Advent of Code 2026 - Day 4, Part 2
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_04b.txt'
INPUT_FILE = '../inputs/input_04.txt'


def parse_input(file_name: str) -> list[str]:
    """Parse input into a list of strings."""
    barcodes = []
    with open(file_name) as file:
        for line in file.readlines():
            barcodes.append(line.strip())
    return barcodes


def is_partial_match(seq: str, code: str) -> bool:
    """Checks if the given sequence (that might contain '?') can match the code.
    However, these matches could be wrong since it does not track that a replaced '?' will
    have to be the same color in all the repeats."""
    if len(seq) == 0:
        return False

    for k in range(len(code)):
        if code[k] == '?' or seq[k % len(seq)] == '?' or code[k] == seq[k % len(seq)]:
            continue
        else:
            return False
    return True


def get_color(idx: int, seq: str, code: str) -> str|None:
    """
    Given a sequence and an index of an '?' character in it, this function tries to find
    the color that will make the repeated sequence match the code.
    """
    # We look at all the repeated positions in the code and collect all the
    # colors we find in a set.
    options = {'?'}
    k = 1
    while idx + k * len(seq) < len(code):
        x = code[idx + k * len(seq)]
        options.add(x)
        k += 1

    # The wildcard option is always there, so if it is the only one,
    # we don't have extra requirements on the color at this index.
    if len(options) == 1:
        return '?'
    if len(options) == 2:
        # Exactly one non-'?' color, so this will be the required color at this index.
        options.remove('?')
        return options.pop()
    # More requirements on the color means we won't be able to satisfy this sequence.
    return None


def find_partial_matches(code: str) -> list[str]:
    """Returns a list of all the partial matches of the code."""
    matches = []
    match = ''
    for c in the_barcode:
        match += c
        if is_partial_match(match, code):
            matches.append(match)
    return matches


def try_full_match(p_match: str, code: str) -> str|None:
    """Try to fill the '?' spots in the given partial match with adequate colors (or '?'),
    so that its repeated version actually fits the code."""
    new_match = ''
    for n, c in enumerate(p_match):
        if c == '?':
            o = get_color(n, p_match, code)
            #print(n, o)
            if o is None:
                return None
            else:
                new_match += o
        else:
            new_match += c
    return new_match


if __name__ == '__main__':
    # Parse input into a list of barcodes.
    barcode_list = parse_input(INPUT_FILE)

    # Merge the barcodes into a single long barcode.
    the_barcode = ''.join(barcode_list)

    # Run through all partial matches and try to see if we can fill them into fully working matches.
    # We are then interested in the smallest such match.
    smallest_match = the_barcode
    for partial_match in find_partial_matches(the_barcode):
        p = try_full_match(partial_match, the_barcode)

        if p is not None:
            if len(p) < len(smallest_match):
                smallest_match = p


    print(f'The smallest match is:')
    print(smallest_match)
    print(f'of length: {len(smallest_match)}')
