"""Core paint calculation business logic."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

COVERAGE_PER_LITER = 10.0


class ValidationError(ValueError):
    """Raised when user input is invalid for paint calculations."""


@dataclass(frozen=True)
class Room:
    length: float
    width: float
    coats: int = 1



def _to_float(value: object, field_name: str) -> float:
    if value is None or isinstance(value, bool):
        raise ValidationError(f"{field_name} must be a number.")
    try:
        numeric = float(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"{field_name} must be a number.") from exc
    if numeric < 0:
        raise ValidationError(f"{field_name} must be zero or greater.")
    return numeric



def _to_int(value: object, field_name: str) -> int:
    if value is None or isinstance(value, bool):
        raise ValidationError(f"{field_name} must be a whole number.")
    try:
        numeric = int(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"{field_name} must be a whole number.") from exc
    if numeric <= 0:
        raise ValidationError(f"{field_name} must be greater than zero.")
    return numeric



def calculate_paint_required(length: object, width: object, coats: object = 1) -> float:
    """Return liters of paint required for one rectangular room.

    Formula: area * coats / coverage_per_liter
    """
    valid_length = _to_float(length, "length")
    valid_width = _to_float(width, "width")
    valid_coats = _to_int(coats, "coats")

    return (valid_length * valid_width * valid_coats) / COVERAGE_PER_LITER



def calculate_total_paint_required(rooms: Iterable[Room]) -> float:
    """Return total liters required for many rooms."""
    total = 0.0
    for room in rooms:
        total += calculate_paint_required(room.length, room.width, room.coats)
    return total
