#!/usr/bin/python3
# Advent of Code 2026 - Day 5, Part 2
# Benedikt Otto
#

# INPUT_FILE = '../examples/example_05.txt'
INPUT_FILE = '../inputs/input_05.txt'

# Parse into a list of buttons (the text on them).
buttons = []
with open(INPUT_FILE) as file:
    for s in file.readline().strip().split(' '):
        buttons.append(s[1:-1])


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


def use_button_safely(button: str, screen: str) -> str:
    """Safety feature: if the returned screen would return a number with
    more than four digits, keep the original screen value."""
    x = use_button(button, screen)
    if len(x) <= 4:
        return x
    else:
        return screen


# Find all the possible screens.
possible_screens = {'0'}
while True:
    new_screens = set()
    # Apply all buttons to all currently known screens and add new ones to new_screens.
    for s in possible_screens:
        for b in buttons:
            x = use_button_safely(b, s)
            if x not in possible_screens:
                new_screens.add(x)
    possible_screens = possible_screens.union(new_screens)

    # We have exhausted all options if no screens have been added this loop.
    if len(new_screens) == 0:
        break

print(f"Possible screens: {possible_screens}")
print(f"Count: {len(possible_screens)}")

possible_screens_sum = sum([int(s) for s in possible_screens])
print(f"Their sum: {possible_screens_sum}")
