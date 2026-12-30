"""Intentional code-injection fixture for branch-scoped scenario testing."""

from flask import request


def evaluate_scenario_input():
    expression = request.args.get("scenario_expression", "")
    return str(eval(expression))
