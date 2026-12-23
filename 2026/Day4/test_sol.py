"""Testing for functions used in the solution to 2026 Day 4

References
- https://docs.pytest.org/en/latest/how-to/parametrize.html#parametrizemark
- https://docs.pytest.org/en/7.1.x/how-to/assert.html#assertions-about-expected-exceptions
"""
import pytest
from sol import (
    compatible_instruction,
    construct_compatible_instruction,
    find_shortest_generating_instruction,
    solve_part_1,
    solve_part_2,
)


@pytest.mark.parametrize(
    "instruction,barcode,expected",
    [
        ("rgbrgbrgbr", "rgbrgbrgbr", True),
        ("rgbrgbrgb", "rgbrgbrgbr", True),
        ("rgbrgb", "rgbrgbrgbr", True),
        ("rgbr", "rgbrgbrgbr", False),
        ("rgb", "rgbrgbrgbr", True),
        ("rg", "rgbrgbrgbr", False),
        ("r", "rgbrgbrgbr", False),
        ("orv", "?rv", True),
        ("vr", "?rv", True),
        ("vrv", "?rv", True),
        ("rv", "?rv", False),
        ("ovyvo", "o??v???y", True),
        ("ovyv", "o??v???y", False),
        ("oryvg", "o??v???y", True),
        ("bvbg", "??bg?v??", True),
        ("yvbg", "??bg?v??", True),
        ("b", "??b?????", True),
        ("b", "???", True),
        ("r", "???", True),
        ("rrovbrgogryybvro", "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", True)
    ]
)
def test_compatible_instruction(instruction: str, barcode: str, expected: bool):
    assert compatible_instruction(instruction=instruction, barcode=barcode) == expected


@pytest.mark.parametrize(
    "barcode,n,expected",
    [
        ("rgbrgbrgbr", 3, "rgb"),
        ("rgbrgbrgbr", 6, "rgbrgb"),
        ("rgbrgbrgbr", 9, "rgbrgbrgb"),
        ("rgbrgbrgbr", 10, "rgbrgbrgbr"),
        ("rgbrgbrgbr", 11, "rgbrgbrgbr?"),
        ("rgbrgbrgbr", 12, "rgbrgbrgbr??"),
        ("?rv", 2, "vr"),
        ("?rv", 3, "?rv"),
        ("?rv", 4, "?rv?"),
        ("o??v???y", 5, "o?yv?"),
        ("??bg?v??", 4, "?vbg"),
        ("??b?????", 1, "b"),
        ("??b?????", 2, "b?"),
        ("??b?????", 3, "??b"),
        ("??b?????", 4, "??b?"),
        ("???", 1, "?"),
        ("???", 2, "??"),
    ]
)
def test_construct_compatible_instruction(barcode: str, n: int, expected: int):
    assert construct_compatible_instruction(barcode=barcode, n=n) == expected


@pytest.mark.parametrize(
    "barcode,n",
    [
        ("rgbrgbrgbr", 1),
        ("rgbrgbrgbr", 2),
        ("rgbrgbrgbr", 4),
        ("rgbrgbrgbr", 7),
        ("?rv", 1),
        ("o??v???y", 3),
        ("o??v???y", 4),
        ("??bg?v??", 3),
    ]
)
def test_construct_compatible_instruction_exception(barcode: str, n: int):
    with pytest.raises(ValueError):
        construct_compatible_instruction(barcode=barcode, n=n)


@pytest.mark.parametrize(
    "barcode,expected",
    [
        ("rgbrgbrgbr", "rgb"),
        ("?rv", "vr"),
        ("o??v???y", "o?yv?"),
        ("??bg?v??", "?vbg"),
        ("??b?????", "b"),
        ("???", "?"),
    ]
)
def test_find_shortest_generating_instruction(barcode: str, expected: int):
    assert find_shortest_generating_instruction(barcode) == expected


@pytest.mark.parametrize(
    "barcodes,expected",
    [
        ([
            "rgbrgbrgbr",
            "?rv",
            "o??v???y",
            "??bg?v??",
            "??b?????",
            "???",
        ], 16)
    ]
)
def test_solve_part_1(barcodes: list[str], expected: int):
    assert solve_part_1(barcodes) == expected


@pytest.mark.parametrize(
    "puzzle_input,expected",
    [
        ((
            "rro??\n"
            "?g\n"
            "?g???\n"
            "??r?????\n"
            "??g?\n"
            "??\n"
            "yy?v?o\n"
            "???v\n"
            "b?g??\n"
            "?y??v?or\n"
            "????r?o\n"
            "??\n"
            "?????\n"
            "?r??v?r"
        ), 16)
    ]
)
def test_solve_part_2(puzzle_input: str, expected: int):
    assert solve_part_2(puzzle_input) == expected
