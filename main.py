"""NOVA language command-line runner."""

from __future__ import annotations

import argparse
from pathlib import Path

from nova.interpreter import NovaInterpreter, NovaError
from nova.tutorial import run_tutorial


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run programs written in the NOVA programming language."
    )
    parser.add_argument("file", nargs="?", help="Path to a .nova program")
    parser.add_argument("--tutorial", action="store_true", help="Start NOVA Academy")
    parser.add_argument("--help-nova", action="store_true", help="Show NOVA commands")
    args = parser.parse_args()

    if args.tutorial:
        run_tutorial()
        return 0

    interpreter = NovaInterpreter()

    if args.help_nova:
        interpreter.show_help()
        return 0

    if args.file:
        path = Path(args.file)
        if not path.is_file():
            print(f"NOVA: file not found: {path}")
            return 1
        try:
            interpreter.run(path.read_text(encoding="utf-8"))
        except (NovaError, OSError) as error:
            print(f"NOVA error: {error}")
            return 1
        return 0

    print("NOVA v0.1 — interactive mode")
    print("Type help# for commands, tutorial# for lessons, or exit to quit.")
    while True:
        try:
            line = input("nova> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if line.strip().lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        try:
            interpreter.run_line(line)
        except NovaError as error:
            print(f"NOVA error: {error}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
