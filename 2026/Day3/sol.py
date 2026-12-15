#!/usr/bin/env python3
"""
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3
Ideas: Group Action, Orbits, Affine linear transformation (rotation)
"""
import os
from collections.abc import Iterator
from dataclasses import dataclass

DIRPATH = os.path.dirname(__file__)


def main():
    """Read the puzzle inputs, then calculate and print the puzzle answers"""
    # Load input file
    with open(os.path.join(DIRPATH, "input.txt"), 'r') as file:
        forest_map = ForestMap(grid=[line.strip() for line in file])

    print(f"Part 1: The answer is {forest_map.count_tree_squares()}")
    print(f"Part 2: The answer is {forest_map.count_tree_squares_with_rotation()}")


@dataclass(frozen=True)
class Square:
    """A grid-aligned square can be defined by the position of its top-left corner and its side length"""
    pos: tuple[int, int]
    length: int

    def corner_coordinates(self) -> tuple[tuple[int, int]]:
        """Return the grid coordinates of this square"""
        x, y = self.pos
        return ((x, y), (x + self.length, y), (x, y + self.length), (x + self.length, y + self.length))

    def generate_rotation_coordinates(self) -> Iterator[tuple[tuple[int, int]]]:
        """Iteratively rotate the corners of the grid-aligned square counter-clockwise along its boundary"""
        x, y = self.pos
        for i in range(self.length):
            yield ((x+i, y), (x + self.length, y+i), (x, y + self.length - i), (x + self.length - i, y + self.length))


def generate_grid_squares(max_size: int) -> Iterator[Square]:
    """Yield coordinates of all possible grid-aligned squares within a given grid size"""
    for i in range(max_size):
        for x in range(max_size - i):
            for y in range(max_size - i):
                yield Square(pos=(x,y), length=i+1)


@dataclass(frozen=True)
class ForestMap:
    grid: list[str]

    @property
    def shape(self) -> tuple[int, int]:
        """Return a tuple indicating the number of rows and columns in the map grid"""
        return len(self.grid), len(self.grid[0]) if self.grid else (0,0)

    def has_tree_square(self, square: Square) -> bool:
        """Identify whether the map contains a tree (#) at each of the four corners of a grid-aligned square."""
        return all(self.grid[x][y] == '#' for x, y in square.corner_coordinates())

    def count_tree_squares(self) -> int:
        """Count the number of times that four trees occur exactly
        at the four corners of a grid-aligned square within the map."""
        return sum(self.has_tree_square(square) for square in generate_grid_squares(max_size=min(self.shape)-1))

    def count_tree_squares_with_rotation(self) -> int:
        """Count the number of times that four trees occur exactly
        at the four corners of a square within the map (allowing for rotated squares)."""
        return sum(
            all(self.grid[x][y] == '#' for x, y in rotated_square_coords)
            for square in generate_grid_squares(max_size=min(self.shape)-1)
            for rotated_square_coords in square.generate_rotation_coordinates()
        )


if __name__ == "__main__":
    main()
