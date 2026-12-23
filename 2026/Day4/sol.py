#!/usr/bin/env python3
"""
--- Day 4: Perilous Pier ---
https://adventofcode.com/2026/day/4
Ideas: Pattern matching with wildcards and repetition; runtime complexity

References
- https://docs.python.org/3/library/itertools.html#itertools.batched
"""
import os

DIRPATH = os.path.dirname(__file__)


def main():
    """Read the puzzle inputs, then calculate and print the puzzle answers"""
    # Load input file
    with open(os.path.join(DIRPATH, "input.txt"), 'r') as file:
        puzzle_input: str = file.read()

    print(f"Part 1: The answer is {solve_part_1(barcodes=puzzle_input.split_lines())}")
    print(f"Part 2: The answer is {solve_part_2(puzzle_input)}")


def solve_part_1(barcodes: list[str]) -> int:
    """Figure out the fewest number of instructions required to reprint each barcode in a list,
    then return the total number of required instructions."""
    return sum(len(find_shortest_generating_instruction(barcode)) for barcode in barcodes)


def solve_part_2(puzzle_input: str) -> int:
    """Return the fewest number of instructions required to reprint a single barcode
    expressed over multiple lines of a string/document."""
    big_barcode: str = puzzle_input.replace("\n", "")
    return len(find_shortest_generating_instruction(big_barcode))


def find_shortest_generating_instruction(barcode: str) -> str:
    """Return a template for the shortest instruction which can generate the given barcode."""
    for n in range(1, len(barcode)+1):
        try:
            return construct_compatible_instruction(barcode, n)
        except ValueError:
            continue


def construct_compatible_instruction(barcode: str, n: int) -> str:
    """Construct an instruction of length n which may generate the given barcode
    if the value of n is compatible. Otherwise raises a ValueError."""
    required_chars: list[str] = ['?' for _ in range(n)]
    for i, char in enumerate(barcode):
        if char == '?':
            # Does not change required characters
            continue
        elif required_chars[i % n] == '?':
            # Add character requirement
            required_chars[i % n] = char
        elif char != required_chars[i % n]:
            # Incompatible requirements
            raise ValueError(
                f"Cannot construct instruction of length {n} for barcode {barcode} due to incompatible requirements. "
                f"Instruction requires both '{required_chars[i % n]}' and '{char}' at position {i % n}."
            )
    return "".join(required_chars)


def compatible_instruction(instruction: str, barcode: str) -> bool:
    """Indicate whether a given barcode printer instruction can generate a reference barcode"""
    n = len(instruction)
    return all(
        compatible_char(char, instruction[i % n])
        for i, char in enumerate(barcode)
    )


def compatible_char(c1: str, c2: str) -> bool:
    """Indicates whether the two input characters are either equal or contain the wildcard '?'"""
    return c1 == '?' or c2 == '?' or c1 == c2


if __name__ == "__main__":
    main()
