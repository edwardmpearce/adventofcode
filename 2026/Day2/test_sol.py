"""Testing for functions used in the solution to 2026 Day 2

References
- https://docs.pytest.org/en/latest/how-to/parametrize.html#parametrizemark
"""
import pytest
from sol import WaypointColour, distance_to_next_waypoint, solve_part_1, solve_part_2


@pytest.mark.parametrize(
    "curr_wp,next_wp,expected",
    [
        ("r", "o", 1),
        ("r", "r", 6),
        ("o", "b", 3),
        ("b", "b", 6),
        ("b", "v", 1),
        ("v", "b", 5),
    ]
)
def test_distance_to_next_waypoint(curr_wp: WaypointColour, next_wp: WaypointColour, expected: int):
    assert distance_to_next_waypoint(curr_wp, next_wp) == expected


@pytest.mark.parametrize(
    "instructions,expected",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]
)
def test_solve_part_1(instructions: str, expected: int):
    assert solve_part_1(instructions) == expected


@pytest.mark.parametrize(
    "instructions,expected",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ]
)
def test_solve_part_2(instructions: str, expected: int):
    assert solve_part_2(instructions) == expected
