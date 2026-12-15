#!/usr/bin/python3
# Advent of Code 2026 - Day 1, Part 2
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_01.txt'
INPUT_FILE = '../inputs/input_01.txt'


def parse_input(file_name: str) -> list[int]:
    """Parse input into a list of IDs."""
    id_list = []
    with open(file_name) as file:
        for line in file.readlines():
            item = int(line.strip())
            id_list.append(item)
    return id_list


def top_n_elements(d: dict[int, int], n: int) -> list[int]:
    """Returns a list of the top n elements in the dictionary d.
    Returns the whole ordered list if n <= 0."""
    prio_list = []
    while len(d) > 0:
        max_items = [i for i in d if d[i] == max(d.values())]
        d = {i: d[i] for i in d if i not in max_items}
        prio_list += max_items
    if n > 0:
        return prio_list[:n]
    else:
        return prio_list


if __name__ == '__main__':
    # Parse input into a list of integers.
    input_list = parse_input(INPUT_FILE)

    # Count each ID.
    id_count = {i: input_list.count(i) for i in input_list}

    # Find the bottom three elements.
    ordered_id = top_n_elements(id_count, 0)
    bottom_three = ordered_id[-3:]
    print(f"Least common IDs: {bottom_three}")
    print(f"Their product: {bottom_three[0] * bottom_three[1] * bottom_three[2]}")
