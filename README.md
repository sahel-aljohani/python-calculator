**English** | [العربية](README.ar.md)

# Python Calculator

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Console](https://img.shields.io/badge/App-Console-lightgrey?style=flat)

A small command-line calculator that adds, subtracts, multiplies and divides two numbers, and keeps running until you quit.

## Features
- Four operations: `+` `-` `*` `/`
- Repeats until you type `q`
- Division by zero prints `undefined` instead of crashing
- Rejects unknown operators and asks again if the input is not a number

## Skills shown
| Area | How it is used |
|---|---|
| Dictionaries | Each operator is a key that points to its function |
| Lambda functions | Short one-line functions for each operation |
| Loops | `while True` with `break` to repeat until the user quits |
| Exception handling | `try/except` for `ZeroDivisionError` and `ValueError` |
| Functions | `read_number()` and `main()` keep the code organized |

## Project structure
```
python-calculator/
├── src/
│   └── calculator.py      # the calculator
└── docs/
    ├── WALKTHROUGH.md     # step-by-step code explanation
    └── WALKTHROUGH.ar.md
```

## How to run
Requires Python 3.
```bash
python src/calculator.py
```

## Example
```
Operators: + - * /   (q to quit)
op or q: +
x: 2
y: 3
5.0
op or q: /
x: 5
y: 0
undefined
op or q: q
```

## Code explanation
Read the step-by-step explanation in **[docs/WALKTHROUGH.md](docs/WALKTHROUGH.md)**.

## Ideas for improvement
- Add more operations, such as power (`**`) and remainder (`%`)
- Let the user type a full expression like `2 + 3`
- Build a graphical version with Tkinter

---
*Personal project — Information Systems, Taibah University.*
