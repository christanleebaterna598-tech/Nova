"""A small, safe interpreter for the NOVA v0.1 language."""

from __future__ import annotations

import ast
import operator
import random
import re
import sys
import time
from typing import Any, Callable


class NovaError(Exception):
    """An error in NOVA source code."""


_BINARY_OPERATORS: dict[type[ast.operator], Callable[[Any, Any], Any]] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
}
_UNARY_OPERATORS: dict[type[ast.unaryop], Callable[[Any], Any]] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


class NovaInterpreter:
    """Executes NOVA commands and stores variables between lines."""

    def __init__(self, input_fn: Callable[[str], str] = input,
                 output_fn: Callable[[str], None] = print) -> None:
        self.variables: dict[str, Any] = {}
        self.input_fn = input_fn
        self.output_fn = output_fn
        self.line_number = 0

    def run(self, source: str) -> None:
        for number, raw_line in enumerate(source.splitlines(), start=1):
            self.line_number = number
            self.run_line(raw_line)

    def run_line(self, raw_line: str) -> None:
        line = raw_line.strip()
        if not line or line.startswith("//"):
            return
        try:
            self._execute(line)
        except NovaError as error:
            raise NovaError(f"line {self.line_number}: {error}") from error
        except (ArithmeticError, TypeError, ValueError, NameError) as error:
            raise NovaError(f"line {self.line_number}: {error}") from error

    def _execute(self, line: str) -> None:
        if line == "clear#":
            self.output_fn("\033[2J\033[H")
            return
        if line == "help#":
            self.show_help()
            return
        if line == "tutorial#":
            from .tutorial import run_tutorial
            run_tutorial()
            return

        match = re.fullmatch(r'show#(.*)#', line)
        if match:
            self.output_fn(str(self._evaluate(match.group(1))))
            return

        match = re.fullmatch(r'let#([A-Za-z_][A-Za-z0-9_]*)#=(.*)#', line)
        if match:
            name, expression = match.groups()
            self.variables[name] = self._evaluate(expression)
            return

        match = re.fullmatch(r'ask#([A-Za-z_][A-Za-z0-9_]*)#', line)
        if match:
            name = match.group(1)
            self.variables[name] = self.input_fn(f"{name}: ")
            return

        match = re.fullmatch(r'add#(.*?)#to#(.*?)#', line)
        if match:
            left, right = (self._evaluate(part) for part in match.groups())
            self.output_fn(str(left + right))
            return

        match = re.fullmatch(r'subtract#(.*?)#from#(.*?)#', line)
        if match:
            amount, original = (self._evaluate(part) for part in match.groups())
            self.output_fn(str(original - amount))
            return

        match = re.fullmatch(r'random#(.*?)#to#(.*?)#', line)
        if match:
            low, high = (self._evaluate(part) for part in match.groups())
            if not isinstance(low, int) or not isinstance(high, int) or isinstance(low, bool) or isinstance(high, bool):
                raise NovaError("random bounds must be whole numbers")
            if low > high:
                raise NovaError("random's first number must be less than or equal to the second")
            self.output_fn(str(random.randint(low, high)))
            return

        match = re.fullmatch(r'wait#(.*?)#', line)
        if match:
            seconds = self._evaluate(match.group(1))
            if not isinstance(seconds, (int, float)) or isinstance(seconds, bool):
                raise NovaError("wait requires a number of seconds")
            if seconds < 0 or seconds > 60:
                raise NovaError("wait must be between 0 and 60 seconds")
            time.sleep(seconds)
            return

        raise NovaError(f"unknown command or invalid syntax: {line}")

    def _evaluate(self, expression: str) -> Any:
        expression = expression.strip()
        if not expression:
            raise NovaError("missing value")
        try:
            tree = ast.parse(expression, mode="eval")
        except SyntaxError as error:
            raise NovaError(f"invalid expression: {expression}") from error
        return self._eval_node(tree.body)

    def _eval_node(self, node: ast.AST) -> Any:
        if isinstance(node, ast.Constant) and isinstance(node.value, (str, int, float, bool)):
            return node.value
        if isinstance(node, ast.Name):
            if node.id not in self.variables:
                raise NovaError(f"unknown variable: {node.id}")
            return self.variables[node.id]
        if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            return _BINARY_OPERATORS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
            return _UNARY_OPERATORS[type(node.op)](self._eval_node(node.operand))
        raise NovaError("unsupported expression; use values, variables, and basic math")

    def show_help(self) -> None:
        lines = [
            "NOVA v0.1 COMMANDS",
            'show#"Hello"#              Display text or an expression',
            'let#score#=100#             Create or update a variable',
            'ask#name#                  Ask the user and save the answer',
            'add#5#to#10#               Display the sum',
            'subtract#10#from#3#        Display 3 - 10',
            'random#1#to#100#           Display a random whole number',
            'wait#1#                    Pause for one second',
            'clear#                    Clear the terminal',
            'help#                     Show this command list',
            'tutorial#                 Start NOVA Academy',
            'exit                       Leave interactive mode',
        ]
        for line in lines:
            self.output_fn(line)
