"""Flask UI layer for paint calculator."""

from __future__ import annotations

from flask import Flask, render_template, request

from paint_calculator.calculator import Room, ValidationError, calculate_total_paint_required


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/")
    def index():
        return render_template("index.html", result=None, error=None)

    @app.post("/calculate")
    def calculate():
        room_count_raw = request.form.get("room_count", "1")

        try:
            room_count = int(room_count_raw)
            if room_count <= 0:
                raise ValidationError("room_count must be greater than zero.")
        except (TypeError, ValueError):
            return render_template("index.html", result=None, error="Room count must be a whole number."), 400

        rooms = []
        try:
            for index in range(1, room_count + 1):
                length = request.form.get(f"length_{index}")
                width = request.form.get(f"width_{index}")
                coats = request.form.get(f"coats_{index}", "1")
                rooms.append(Room(length=length, width=width, coats=coats))
            total_liters = calculate_total_paint_required(rooms)
        except (TypeError, ValueError, ValidationError) as exc:
            return render_template("index.html", result=None, error=str(exc)), 400

        return render_template("index.html", result=round(total_liters, 2), error=None)

    return app


app = create_app()
