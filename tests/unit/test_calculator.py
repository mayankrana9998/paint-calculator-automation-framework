import pytest

from paint_calculator.calculator import (
    Room,
    ValidationError,
    calculate_paint_required,
    calculate_total_paint_required,
)


@pytest.mark.parametrize(
    "length,width,coats,expected",
    [
        (10, 10, 1, 10.0),
        (12.5, 8, 2, 20.0),
        (0, 10, 1, 0.0),
        (1000, 2000, 3, 600000.0),
    ],
)
def test_calculate_paint_required_valid(length, width, coats, expected):
    assert calculate_paint_required(length, width, coats) == pytest.approx(expected)


@pytest.mark.parametrize(
    "length,width,coats",
    [
        (-1, 10, 1),
        (10, -1, 1),
        (10, 10, -1),
        (10, 10, 0),
    ],
)
def test_calculate_paint_required_negative_or_invalid_values_raise(length, width, coats):
    with pytest.raises(ValidationError):
        calculate_paint_required(length, width, coats)


@pytest.mark.parametrize(
    "length,width,coats",
    [
        ("abc", 10, 1),
        (10, "abc", 1),
        (10, 10, "abc"),
        (None, 10, 1),
        (10, None, 1),
        (10, 10, None),
    ],
)
def test_calculate_paint_required_invalid_types_raise(length, width, coats):
    with pytest.raises(ValidationError):
        calculate_paint_required(length, width, coats)


def test_calculate_total_paint_required_multiple_rooms():
    rooms = [
        Room(length=10, width=10, coats=1),
        Room(length=5, width=4, coats=2),
    ]

    assert calculate_total_paint_required(rooms) == pytest.approx(14.0)
