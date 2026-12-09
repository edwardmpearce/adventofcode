"""Testing for functions used in the solution to 2026 Day 5

References
- https://docs.pytest.org/en/latest/how-to/parametrize.html#parametrizemark
"""
import pytest
from sol import button_function, solve_part_1, solve_part_2


@pytest.mark.parametrize(
    "start,button_label,expected",
    [
        (0, "[3]", 3),
        (3, "[3]", 33),
        (0, "[*11]", 0),
        (123, "[*11]", 1353),
        (118, "[/7]", 16),
        (16, "[/7]", 2),
        (2, "[/7]", 0),
        (101, "1->8", 808),
        (101, "0->8", 181),
        (0, "0->8", 8),
        (101, "5->7", 101),
        (8, "[oct]", 10),
        (10, "[oct]", 12),
        (123, "[oct]", 173),
        (173, "[oct]", 255),
        (265, "[bksp]", 26),
        (26, "[bksp]", 2),
        (2, "[bksp]", 0),
        (0, "[bksp]", 0),
    ]
)
def test_button_function(start: int, button_label: str, expected: int):
    assert button_function(button_label)(start) == expected


@pytest.mark.parametrize(
    "puzzle_input,expected",
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268),
    ]
)
def test_solve_part_1(puzzle_input: str, expected: int):
    assert solve_part_1(puzzle_input) == expected


@pytest.mark.parametrize(
    "puzzle_input,expected",
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
    ]
)
def test_solve_part_2(puzzle_input: str, expected: int):
    assert solve_part_2(puzzle_input) == expected
