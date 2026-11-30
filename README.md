# ohtuvarasto

[![Badge](https://github.com/nkorsman/ohtuvarasto/actions/workflows/main.yml/badge.svg)](https://github.com/nkorsman/ohtuvarasto/actions)
[![codecov](https://codecov.io/github/nkorsman/ohtuvarasto/graph/badge.svg?token=AKGFZGLDLE)](https://codecov.io/github/nkorsman/ohtuvarasto)

## Web interface

Install dependencies with `uv sync`, then start the app with `uv run python src/app.py`.
Open http://127.0.0.1:5000 to create warehouses and add or remove stock. Warehouse
data is kept in memory and is reset when the app restarts.
