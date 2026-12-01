#!/usr/bin/env python3
"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
Sorting element counts

"""
import math
import os
from collections import Counter

DIRPATH = os.path.dirname(__file__)


def main():
    """Read the puzzle inputs, then calculate and print the puzzle answers"""
    # Load input file
    with open(os.path.join(DIRPATH, "input.txt"), 'r') as file:
        container_ids: list[int] = [int(container_id) for container_id in file]

    print(f"Part 1: The answer is {solve_part_1(container_ids)}")
    print(f"Part 2: The answer is {solve_part_2(container_ids)}")


def sort_by_frequency(values: list[int]) -> list[tuple[int, int]]:
    """List the most common elements and their counts from the most common to the least."""
    return Counter(values).most_common()


def solve_part_1(container_ids: list[int]) -> int:
    """Return the product of the three most common values in a list of integers"""
    return math.prod(val for val, freq in sort_by_frequency(container_ids)[:3])


def solve_part_2(container_ids: list[int]) -> int:
    """Return the product of the three least common values in a list of integers"""
    return math.prod(val for val, freq in sort_by_frequency(container_ids)[-3:])


if __name__ == "__main__":
    main()
