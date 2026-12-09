#!/usr/bin/env python3
"""
--- Day 5: Rhythmic Factory ---
https://adventofcode.com/2026/day/5
Part 1: Simulate buttons on a calculator/microwave
Part 2: Find all nodes in an infinite graph that satisfy a boundary condition
Ideas: French Railway Metric, open balls (number of button presses, absolute value relative to origin)

References
- https://docs.python.org/3/builtins/functions.html#oct
- https://docs.python.org/3/builtins/stdtypes.html#set-types-set-frozenset
- https://docs.python.org/3/library/itertools.html#itertools.product
"""
import itertools
import os
from collections.abc import Callable

DIRPATH = os.path.dirname(__file__)


def main():
    """Read the puzzle inputs, then calculate and print the puzzle answers"""
    # Load input file
    with open(os.path.join(DIRPATH, "input.txt"), 'r') as file:
        puzzle_input = file.read()

    print(f"Part 1: The answer is {solve_part_1(puzzle_input)}")
    print(f"Part 2: The answer is {solve_part_2(puzzle_input)}")


def solve_part_1(puzzle_input: str) -> int:
    """Calculate the sum of every number reachable in at most three button presses,
    starting from the screen displaying 0."""
    buttons: dict[str, Callable[[int], int]] = {
        button_label: button_function(button_label) for button_label in puzzle_input.split()
    }

    reachable_values: set[int] = {0}
    # Iterate over ordered tuples of button presses of size up to 3
    for i in range(1, 4):
        for press_order in itertools.product(buttons.values(), repeat=i):
            # Apply the button presses starting from a display value of 0
            value = 0
            for func in press_order:
                value = func(value)
            # Store the result in a set to remove duplicates
            reachable_values.add(value)
    # Sum the contents of the set
    return sum(reachable_values)


def solve_part_2(puzzle_input: str) -> int:
    """Calculate the sum of every number reachable starting from the screen displaying 0,
    subject to a display length of at most four digits.
    If a button would cause the value displayed by the screen to exceed four digits,
    that button instead does nothing.
    """
    buttons: dict[str, Callable[[int], int]] = {
        button_label: button_function(button_label) for button_label in puzzle_input.split()
    }

    reachable_values: set[int] = {0}
    new_reachable_values: set[int] = {0}
    while new_reachable_values:
        # Find values reachable in one button press from the previous set
        # filtering to exclude values exceeding four digits or seen before
        new_reachable_values = {
            func(value)
            for value in new_reachable_values
            for func in buttons.values()
            if func(value) < 10000
        } - reachable_values
        reachable_values |= new_reachable_values
    return sum(reachable_values)


def button_function(button_label: str) -> Callable[[int], int]:
    """Parse a button label into a function on integer values"""
    button_label = button_label.strip("[]")

    if button_label.isdigit():
        def append_digit_by(value: int) -> int:
            """Append a digit to the displayed value.
            If the displayed value was 0, it is replaced with the digit instead.
            """
            return int(str(value) + button_label)
        return append_digit_by

    if button_label[0] == "*":
        def multiply_by(value: int) -> int:
            """Multiply the displayed value by another number."""
            return value * int(button_label[1:])
        return multiply_by

    if button_label[0] == "/":
        def divide_by(value: int) -> int:
            """Divide the displayed value by another number, rounding down."""
            return value // int(button_label[1:])
        return divide_by

    if "->" in button_label:
        old_digit, new_digit = button_label.split("->")
        def replace_digits(value: int) -> int:
            """Replaces all instances of digit in the displayed value with another"""
            return int(str(value).replace(old_digit, new_digit))
        return replace_digits

    if button_label == "oct":
        return octal_representation
    if button_label == "bksp":
        return backspace


def octal_representation(value: int) -> int:
    """Replaces the displayed value with the digits of its octal representation
    References
    - https://docs.python.org/3/builtins/functions.html#oct
    - https://docs.python.org/3/builtins/functions.html#format
    """
    return int(format(value, 'o'))


def backspace(value: int) -> int:
    """Remove the rightmost digit of the displayed value.
    If the displayed value only had one digit, the value becomes 0 instead.
    """
    return int(str(value)[:-1] or 0)


if __name__ == "__main__":
    main()
