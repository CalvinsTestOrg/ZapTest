"""Intentional vulnerability for validating Eureka pull request reviews."""

from flask import request


def evaluate_review_input():
    expression = request.args.get("review_expression", "")
    return str(eval(expression))
