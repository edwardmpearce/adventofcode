#!/usr/bin/env python3
"""
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2
Ideas: Modular arithmetic, equivalence classes
"""
import os
from collections import Counter
from typing import Literal

DIRPATH = os.path.dirname(__file__)


def main():
    """Read the puzzle inputs, then calculate and print the puzzle answers"""
    # Load input file
    with open(os.path.join(DIRPATH, "input.txt"), 'r') as file:
        instructions = file.read().strip()

    print(f"Part 1: The answer is {solve_part_1(instructions)}")
    print(f"Part 2: The answer is {solve_part_2(instructions)}")


WaypointColour = Literal['r', 'o', 'y', 'g', 'b', 'v']
WAYPOINT_ORDER: dict[WaypointColour, int] = {c: idx for idx, c in enumerate("roygbv")}
num_waypoints = len(WAYPOINT_ORDER)


def distance_to_next_waypoint(curr_wp: WaypointColour, next_wp: WaypointColour) -> int:
    """Return the distance from the current waypoint to the very next waypoint of the indicated colour."""
    index_diff: int = (WAYPOINT_ORDER[next_wp] - WAYPOINT_ORDER[curr_wp]) % num_waypoints
    return index_diff or num_waypoints


def solve_part_1(instructions: str) -> int:
    """Calculate the distance a farming robot to travels following an instruction program
    of coloured waypoints to visit along a sequence where colours repeat in an ordered pattern,
    assuming the robot starts on a red (r) waypoint.
    """
    curr_wp, total_dist = 'r', 0
    for c in instructions:
        total_dist += distance_to_next_waypoint(curr_wp, c)
        curr_wp = c
    return total_dist


def solve_part_2(instructions: str) -> int:
    """Calculate the distance the robot would travel if the input instructions were sorted to
    locally maximise the distance travelled with the next instruction step.
    """
    colour_counts = Counter(instructions)
    curr_wp, total_dist = 'r', 0
    # Move to successive waypoints of the same colour as these are the furthest each time
    total_dist += num_waypoints * colour_counts[curr_wp]
    colour_counts[curr_wp] = 0

    while (next_wp_candidates := [colour for colour, count in colour_counts.items() if count > 0]):
        # Identify the next furthest waypoint colour and move to it with the next instruction
        next_wp = max(next_wp_candidates, key=lambda colour: distance_to_next_waypoint(curr_wp, colour))
        total_dist += distance_to_next_waypoint(curr_wp, next_wp)
        colour_counts[next_wp] -= 1
        curr_wp = next_wp
        # Move to successive waypoints of the same colour as these are the furthest each time
        total_dist += num_waypoints * colour_counts[curr_wp]
        colour_counts[curr_wp] = 0
    return total_dist


if __name__ == "__main__":
    main()
