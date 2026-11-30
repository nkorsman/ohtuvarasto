from math import isfinite

from flask import (
    Flask,
    current_app,
    redirect,
    render_template,
    request,
    url_for,
)

from varasto import Varasto


def _warehouses():
    return current_app.extensions["warehouses"]


def _warehouse(warehouse_id):
    return next(
        (item for item in _warehouses() if item["id"] == warehouse_id), None
    )


def _error(message):
    return render_template(
        "index.html", warehouses=_warehouses(), error=message
    ), 400


def _positive_number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None

    if not isfinite(number) or number <= 0:
        return None
    return number


def index():
    return render_template("index.html", warehouses=_warehouses())


def create_warehouse():
    warehouses = _warehouses()
    name = request.form.get("name", "").strip()
    capacity = _positive_number(request.form.get("capacity"))
    if not name or capacity is None:
        return _error("Enter a warehouse name and a positive capacity.")

    warehouses.append(
        {"id": len(warehouses) + 1, "name": name, "stock": Varasto(capacity)}
    )
    return redirect(url_for("index"))


def update_stock(warehouse_id):
    warehouse = _warehouse(warehouse_id)
    if warehouse is None:
        return "Warehouse not found", 404

    action = request.form.get("action")
    amount = _positive_number(request.form.get("amount"))
    if action not in {"add", "remove"} or amount is None:
        return _error("Choose an action and enter a positive quantity.")

    if action == "add":
        warehouse["stock"].lisaa_varastoon(amount)
    else:
        warehouse["stock"].ota_varastosta(amount)
    return redirect(url_for("index"))


def create_app():
    app = Flask(__name__)
    app.extensions["warehouses"] = []
    app.add_url_rule("/", view_func=index)
    app.add_url_rule(
        "/warehouses", view_func=create_warehouse, methods=["POST"]
    )
    app.add_url_rule(
        "/warehouses/<int:warehouse_id>/stock",
        view_func=update_stock,
        methods=["POST"],
    )
    return app


if __name__ == "__main__":
    create_app().run()
