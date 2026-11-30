from math import isfinite

from flask import (
    Flask,
    redirect,
    render_template,
    request,
    url_for,
)

from varasto import Varasto


app = Flask(__name__)
warehouses = []


def _warehouse(warehouse_id):
    return next(
        (item for item in warehouses if item["id"] == warehouse_id), None
    )


def _error(message):
    return render_template(
        "index.html", warehouses=warehouses, error=message
    ), 400


def _positive_number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None

    if not isfinite(number) or number <= 0:
        return None
    return number


@app.route("/")
def index():
    return render_template("index.html", warehouses=warehouses)


@app.route("/warehouses", methods=["POST"])
def create_warehouse():
    name = request.form.get("name", "").strip()
    capacity = _positive_number(request.form.get("capacity"))
    if not name or capacity is None:
        return _error("Enter a warehouse name and a positive capacity.")

    warehouses.append(
        {"id": len(warehouses) + 1, "name": name, "stock": Varasto(capacity)}
    )
    return redirect(url_for("index"))


@app.route("/warehouses/<int:warehouse_id>/stock", methods=["POST"])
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


if __name__ == "__main__":
    app.run()
