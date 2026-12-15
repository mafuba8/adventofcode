#!/usr/bin/python3
# Advent of Code 2026 - Day 5, Part 1
# Benedikt Otto
#
from itertools import product

# INPUT_FILE = '../examples/example_05.txt'
INPUT_FILE = '../inputs/input_05.txt'


def parse_input(file_name: str) -> list[str]:
    """Parse into a list of buttons (the text on them)."""
    buttons = []
    with open(file_name) as file:
        for s in file.readline().strip().split(' '):
            buttons.append(s[1:-1])
    return buttons


def use_button(button: str, screen: str) -> str:
    """Executes the operation associated to the button to the digits on the screen."""
    if button.isdigit():
        # Append the digit to screen or overwrite a zero.
        if screen == '0':
            return button
        else:
            return screen + button

    elif button[0] == '*':
        # Multiply the value of screen.
        n = int(button[1])
        return str(int(screen) * n)

    elif button[0] == '/':
        # Divide the value of screen.
        n = int(button[1])
        return str(int(screen) // n)

    elif '->' in button:
        # Replace all o
        a, b = button.split('->')
        return screen.replace(a, b)

    elif button == 'oct':
        # Convert the screen value into octal, then cut of the '0o' part.
        x = oct(int(screen))
        return x[2:]

    elif button == 'bksp':
        # Remove rightmost digit. If the screen only had one digit, return '0'.
        if len(screen) <= 1:
            return '0'
        else:
            return screen[:-1]

    else:
        raise Exception(f'Unknown button: {button}')


if __name__ == '__main__':
    # Parse input into a list of buttons.
    button_list = parse_input(INPUT_FILE)

    # Run through all combinations of buttons and see what the screen will look like.
    possible_numbers = set()
    for b1, b2, b3 in product(button_list, button_list, button_list):
        state = '0'
        state = use_button(b1, state)
        state = use_button(b2, state)
        state = use_button(b3, state)
        print(f'Button [{b1}][{b2}][{b3}]: {state}')
        possible_numbers.add(int(state))

    print(f"Number of possible states: {len(possible_numbers)}")
    print(f"Their sum: {sum(possible_numbers)}")
