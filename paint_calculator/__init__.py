"""paint_calculator package."""

from paint_calculator.calculator import (
    Room,
    ValidationError,
    calculate_paint_required,
    calculate_total_paint_required,
)


def create_app():
    from paint_calculator.app import create_app as _create_app

    return _create_app()


__all__ = [
    "create_app",
    "Room",
    "ValidationError",
    "calculate_paint_required",
    "calculate_total_paint_required",
]
