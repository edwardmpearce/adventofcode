"""Testing for functions used in the solution to 2026 Day 1

References
- https://docs.pytest.org/en/latest/how-to/fixtures.html
"""
import pytest
from sol import solve_part_1, solve_part_2


@pytest.fixture
def example_container_ids() -> list[int]:
    return [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76
    ]


def test_solve_part_1(example_container_ids: list[int]):
    assert solve_part_1(example_container_ids) == 186276


def test_solve_part_2(example_container_ids: list[int]):
    assert solve_part_2(example_container_ids) == 193050
