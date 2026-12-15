#!/usr/bin/python3
# Advent of Code 2026 - Day 9, Part 2
# Benedikt Otto
#
# Finding a Hamiltonian cycle is a notoriously hard problem, so a backtracking approach will naturally be
# computationally intensive. However, we can abuse the fact that as a puzzle the solution must exist and be
# unique. So we can gradually add traces to the board and check that this won't cause the board to have one
# smaller cycle. This works as follows:
#   1) For each tile with a damaged trace '.', find all the possible traces that can fit there.
#   2) Putting in such a trace will force more tiles in the board to allow only one choice.
#   3) Fill out the board similar to part 1 and check if the filled-out board will have a cycle.
#   4) If the cycle does not encompass the whole board, the trace we chose earlier was not valid, and we can remove
#      this choice.
#   5) However, if the resulting cycle is the whole board, we are done.
#

# INPUT_FILE = '../examples/example_09b.txt'
INPUT_FILE = '../inputs/input_09.txt'

Point = tuple[int, int]
Board = dict[Point, str]

# Directions can be U(P), D(OWN), L(EFT) or R(IGHT).
CONNECTORS = {'#': (), '.': ('U', 'D', 'L', 'R'),
              '|': ('U', 'D'), '-': ('L', 'R'),
              'F': ('D', 'R'), '7': ('D', 'L'),
              'L': ('U', 'R'), 'J': ('U', 'L')}
OPPOSITE_DIR = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
TRACE_LEAVE_DIRECTION = {'|': {'U': 'U', 'D': 'D'}, '-': {'L': 'L', 'R': 'R'},
                         'F': {'U': 'R', 'L': 'D'}, '7': {'U': 'L', 'R': 'D'},
                         'L': {'D': 'R', 'L': 'U'}, 'J': {'D': 'L', 'R': 'U'}}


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
        for v in [p for p in board if board[p] == '.']:
            trace = find_trace(v, board)
            if trace is not None:
                board[v] = trace
                added_traces = True
    return board


def find_loop(position: Point, board: Board) -> int|None:
    """Checks if there is a loop in the given board that starts at this position. Returns the length of the
    loop, if it exists, or None, if there is no loop."""
    path = []
    # Choose a random direction from the starting position.
    if position in board and board[position] in '|-F7LJ':
        direction = CONNECTORS[board[position]][0]
    else:
        return None

    # Walk along the path, updating the current position and direction depending on the current trace.
    while True:
        if position in path:
            return len(path)  # Loop found.

        # Update current position.
        x, y = position
        neighbors = {'U': (x - 1, y), 'D': (x + 1, y), 'L': (x, y - 1), 'R': (x, y + 1)}
        next_pos = neighbors[direction]

        # Find current trace and update positions and directions.
        if next_pos in board:
            trace = board[next_pos]
        else:
            return None  # We have left the board.

        if trace in '.#':
            return None  # Loop cannot end in '.' or '#'.
        if trace in '|-F7LJ':
            if direction in TRACE_LEAVE_DIRECTION[trace]:
                path.append(position)
                position = next_pos
                direction = TRACE_LEAVE_DIRECTION[trace][direction]
            else:
                return None


def fully_repair(board: Board) -> Board:
    """Fully repairs the given board, causing its traces to form one single loop."""
    target_loop_size = len([p for p in board if board[p] != '#'])

    while True:
        # For each spot with '.', try every possible trace and see if the filled-up board will have a loop.
        vertices = {p for p in board if board[p] == '.'}
        print(f'We need to fill in {len(vertices)} spots with the right traces...')
        for v in vertices:
            working_traces = []
            for trace in possible_traces(v, board):
                # Add that trace to a copy of the board and fill it up as in part 1.
                test_board = board.copy()
                test_board[v] = trace
                test_board = fill_board(test_board)

                # Check if the resulting board has a loop.
                if l := find_loop(v, test_board):
                    # The only loop that is allowed is one where we get around the whole board.
                    if l == target_loop_size:
                        return test_board
                else:
                    working_traces.append(trace)
            # If we end up with only one valid trace for v, put it into the board and retry.
            if len(working_traces) == 1:
                print(f'  we can put in {working_traces[0]} in the spot {v}.')
                board[v] = working_traces[0]
            board = fill_board(board)


if __name__ == '__main__':
    # Parse input into a dict[key=Point, val=char].
    mainboard = parse_input(INPUT_FILE)

    # Fill all the traces where we only have one option.
    mainboard = fill_board(mainboard)

    print(f'Partially repaired mainboard:')
    print_mainboard(mainboard)

    # Fully repair the mainboard so that it only has one big loop.
    mainboard = fully_repair(mainboard)

    print(f'Completely repaired mainboard:')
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
