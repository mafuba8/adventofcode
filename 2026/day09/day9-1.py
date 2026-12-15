#!/usr/bin/python3
# Advent of Code 2026 - Day 9, Part 1
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_09b.txt'
INPUT_FILE = '../inputs/input_09.txt'

Point = tuple[int, int]
Board = dict[Point, str]

# Directions can be 'UP', 'DOWN', 'LEFT' or 'RIGHT'.
OPPOSITE_DIR = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
CONNECTORS = {'#': (), '.': ('U', 'D', 'L', 'R'),
              '|': ('U', 'D'), '-': ('L', 'R'),
              'F': ('D', 'R'), '7': ('D', 'L'),
              'L': ('U', 'R'), 'J': ('U', 'L')}


def parse_input(file_name: str) -> Board:
    """Parses the input into a dict of xy-coords: chars."""
    mainboard_dict = {}
    with open(file_name) as file:
        for row_num, row in enumerate(file.readlines()):
            for col_num, c in enumerate(row.strip()):
                mainboard_dict[(row_num, col_num)] = c
    return mainboard_dict


def print_mainboard(board: Board):
    """Prints the mainboard like in the examples."""
    print()
    max_x = max([x for x,y in board]) + 1
    max_y = max([y for x,y in board]) + 1
    for x in range(max_x):
        for y in range(max_y):
            print(board[(x, y)], end='')
        print()
    print()


def has_connector(position: Point|None, direction: str, board: Board) -> bool:
    """Checks if the given position has a connector in that direction."""
    global CONNECTORS
    if position is None:
        return False
    tile = board[position]
    return direction in CONNECTORS[tile]


def get_neighbor(position: Point, direction: str, board: Board) -> Point|None:
    """Returns the coordinates of the point that is adjacent to the given position,
    if it exists, or None if it doesn't."""
    x, y = position
    neighbor = {'U': (x-1, y), 'D': (x+1, y), 'L': (x, y-1), 'R': (x, y+1)}
    n = neighbor[direction]
    if n in board:
        return n
    return None


def can_fit_trace(position: Point, trace: str, board: Board) -> bool:
    """Checks if the given trace could work in the position."""
    for d in ['U', 'D', 'L', 'R']:
        n = get_neighbor(position, d, board)

        # Both connectors of trace must have compatible neighbors.
        if d in CONNECTORS[trace]:
            if not has_connector(n, OPPOSITE_DIR[d], board):
                return False

        # Directions of position without connectors must have no neighbor (None),
        # or the tile '.', or a tile without a compatible connector.
        if d not in CONNECTORS[trace]:
            x = n is None or board[n] == '.' or not has_connector(n, OPPOSITE_DIR[d], board)
            if not x:
                return False
    return True


def possible_traces(position: Point, board: Board) -> list[str]:
    """Returns a list of all possible traces that can fit into this position."""
    traces = []
    for trace in '|-F7LJ':
        if can_fit_trace(position, trace, board):
            traces.append(trace)
    return traces


def find_trace(position: Point, board: Board) -> str|None:
    """Finds the trace that will fit the position."""
    traces = possible_traces(position, board)

    # Only return a trace if it is the only possible trace for that spot.
    if len(traces) == 1:
        return traces[0]
    return None


def fill_board(board: Board) -> Board:
    """Fills the board with traces on all the spots where there can only be one possible trace."""
    # Gradually add traces until we cannot add any more traces.
    added_traces = True
    while added_traces:
        added_traces = False
        for coord in [p for p in board if board[p] == '.']:
            tr = find_trace(coord, board)
            if tr is not None:
                board[coord] = tr
                added_traces = True
    return board


if __name__ == '__main__':
    # Parse input into a dict[key=Point, val=char].
    mainboard = parse_input(INPUT_FILE)

    # Fill all the traces where we only have one option.
    mainboard = fill_board(mainboard)

    print(f'Partially repaired mainboard:')
    print_mainboard(mainboard)

    # Calculate the print time for the new mainboard.
    print_time = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    total_print_time = 0
    for xy in mainboard:
        t = mainboard[xy]
        if t not in '.#':
            position_factor = 1 + xy[0] + 1000 * xy[1]
            total_print_time += print_time[t] * position_factor

    print(f'Total print time is: {total_print_time}.')
