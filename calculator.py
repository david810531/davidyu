#!/usr/bin/env python3
"""A small safe command-line calculator."""

from __future__ import annotations

import argparse
import ast
import operator
from collections.abc import Callable


Number = int | float


class CalculatorError(ValueError):
    """Raised when an expression cannot be evaluated by the calculator."""


_BINARY_OPERATORS: dict[type[ast.operator], Callable[[Number, Number], Number]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPERATORS: dict[type[ast.unaryop], Callable[[Number], Number]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

_MAX_POWER_ABS = 10_000


def _evaluate_node(node: ast.AST) -> Number:
    if isinstance(node, ast.Expression):
        return _evaluate_node(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp):
        operator_type = type(node.op)
        if operator_type not in _BINARY_OPERATORS:
            raise CalculatorError(f"Unsupported operator: {operator_type.__name__}")

        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > _MAX_POWER_ABS:
            raise CalculatorError("Exponent is too large")
        try:
            return _BINARY_OPERATORS[operator_type](left, right)
        except ZeroDivisionError as exc:
            raise CalculatorError("Cannot divide by zero") from exc
        except OverflowError as exc:
            raise CalculatorError("Result is too large") from exc

    if isinstance(node, ast.UnaryOp):
        operator_type = type(node.op)
        if operator_type not in _UNARY_OPERATORS:
            raise CalculatorError(f"Unsupported unary operator: {operator_type.__name__}")
        return _UNARY_OPERATORS[operator_type](_evaluate_node(node.operand))

    raise CalculatorError("Only numbers, parentheses, and arithmetic operators are allowed")


def calculate(expression: str) -> Number:
    """Evaluate a basic arithmetic expression safely."""
    if not expression.strip():
        raise CalculatorError("Expression cannot be empty")

    try:
        parsed = ast.parse(expression, mode="eval")
    except SyntaxError as exc:
        raise CalculatorError("Invalid expression") from exc

    return _evaluate_node(parsed)


def _format_result(value: Number) -> str:
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def _run_repl() -> int:
    print("Calculator ready. Type an expression, or 'q' to quit.")
    while True:
        try:
            expression = input("> ")
        except EOFError:
            print()
            return 0

        if expression.strip().lower() in {"q", "quit", "exit"}:
            return 0

        try:
            print(_format_result(calculate(expression)))
        except CalculatorError as exc:
            print(f"Error: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Safe command-line calculator")
    parser.add_argument(
        "expression",
        nargs="*",
        help="Expression to evaluate, for example: '2 + 3 * 4'. If omitted, starts interactive mode.",
    )
    args = parser.parse_args()

    if not args.expression:
        return _run_repl()

    expression = " ".join(args.expression)
    try:
        print(_format_result(calculate(expression)))
    except CalculatorError as exc:
        parser.exit(status=1, message=f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
