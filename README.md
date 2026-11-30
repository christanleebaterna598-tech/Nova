# NOVA Programming Language

**NOVA** is a small, beginner-friendly interpreted programming language built around the command style:

```nova
show#"Hello, world!"#
```

This repository contains the NOVA v0.1 interpreter, examples, tests, and a built-in tutorial. The interpreter is written in Python 3 and has no third-party dependencies.

## Run NOVA

Install Python 3.10 or newer, then run:

```bash
python main.py
```

Run a NOVA program:

```bash
python main.py examples/hello.nova
```

Start NOVA Academy:

```bash
python main.py --tutorial
```

Show the command reference:

```bash
python main.py --help-nova
```

## NOVA v0.1 commands

| Command | Example | Description |
|---|---|---|
| Output | `show#"Hello"#` | Display a value or expression |
| Variable | `let#score#=100#` | Store a value |
| Input | `ask#name#` | Ask the user and save their answer |
| Addition | `add#5#to#10#` | Display the sum |
| Subtraction | `subtract#10#from#3#` | Subtract 10 from 3 |
| Random | `random#1#to#100#` | Display a random integer in the range |
| Wait | `wait#1#` | Pause for seconds |
| Clear | `clear#` | Clear the terminal |
| Help | `help#` | Display command help |
| Tutorial | `tutorial#` | Start NOVA Academy |

## Variables and expressions

```nova
let#name#="NOVA"#
let#year#=2026#
show#"Welcome to " + name#
show#year + 1#
```

Each command goes on its own line. Text values use single or double quotes. Variable names may contain letters, digits, and underscores, but cannot start with a digit. Expressions support basic arithmetic and string concatenation. NOVA reports errors with line numbers.

## Project layout

```text
Nova/
├── main.py
├── nova/
│   ├── __init__.py
│   ├── interpreter.py
│   └── tutorial.py
├── examples/
│   ├── hello.nova
│   └── variables.nova
└── tests/
    └── test_nova.py
```

## Roadmap

- [x] Output, variables, input, arithmetic, random numbers
- [x] Help command and interactive tutorial
- [x] Example programs and automated tests
- [ ] Conditions and comparisons
- [ ] Repeat loops
- [ ] User-defined functions
- [ ] Lists and modules

NOVA is an educational project. Contributions and ideas are welcome.
