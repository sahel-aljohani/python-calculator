**English** | [العربية](WALKTHROUGH.ar.md)

# Code Walkthrough — Python Calculator

`src/calculator.py` has three parts:

| Part | Job |
|---|---|
| `OPERATIONS` | A dictionary that links each operator to the function that does it |
| `read_number()` | Asks for a number until the input is valid |
| `main()` | The loop: read the operator, read the numbers, print the result |

---

## 1. The operations dictionary
```python
OPERATIONS = {
    '+': lambda x, y: x + y,
    '-': lambda x, y: x - y,
    '*': lambda x, y: x * y,
    '/': lambda x, y: x / y,
}
```
- A **dictionary** stores pairs of `key: value`. Here the key is the operator the user types, and the value is a function.
- `lambda x, y: x + y` is a **lambda**: a small function without a name. It is the same as:
  ```python
  def add(x, y):
      return x + y
  ```
- `OPERATIONS['+']` gives back the adding function, and `OPERATIONS['+'](2, 3)` calls it and returns `5`.

**Why use a dictionary instead of `if / elif`?** Without it, the code would need a branch for every operator:
```python
if op == '+':
    result = x + y
elif op == '-':
    result = x - y
...
```
With the dictionary, one line, `OPERATIONS[op](x, y)`, works for every operator. Adding a new one, for example `'%': lambda x, y: x % y`, needs only one new line.

---

## 2. `read_number()` — safe input
```python
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Please enter a number.')
```
- `input()` always returns text, so `float()` converts it to a number.
- If the text is not a number, for example `abc`, `float()` raises a **`ValueError`**.
- `except ValueError` catches it, prints a message, and the `while True` loop asks again.
- `return` ends the function as soon as a valid number is read, which also ends the loop.

Without this function, typing a letter would crash the program.

---

## 3. `main()` — the main loop
```python
print('Operators: + - * /   (q to quit)')
while True:
    op = input('op or q: ').strip()
    if op == 'q':
        break
```
- `while True` repeats forever, until something stops it.
- `.strip()` removes spaces, so `" + "` is treated as `"+"`.
- Typing `q` runs **`break`**, which leaves the loop and ends the program.

### Checking the operator
```python
if op not in OPERATIONS:
    print('Unknown operator. Use + - * /')
    continue
```
- `op not in OPERATIONS` checks whether the operator is one of the dictionary's keys.
- **`continue`** skips the rest of the loop and goes back to asking for the operator. Without this check, an unknown operator would cause a `KeyError` crash.

### Calculating
```python
x = read_number('x: ')
y = read_number('y: ')

try:
    print(OPERATIONS[op](x, y))
except ZeroDivisionError:
    print('undefined')
```
1. Read the two numbers safely.
2. `OPERATIONS[op]` picks the function; `(x, y)` runs it.
3. Dividing by zero raises a **`ZeroDivisionError`**; the `except` prints `undefined`, because division by zero has no answer in math.

---

## 4. `if __name__ == '__main__'`
```python
if __name__ == '__main__':
    main()
```
Python sets `__name__` to `'__main__'` only when the file is run directly. If another file imports `calculator.py` (for example to reuse `OPERATIONS`), `main()` does not start by itself. This is the standard way to organize a Python script.

---

## 5. Program flow
```
start
  │
  ▼
ask for operator ──"q"──► end
  │
  ├── unknown ──► "Unknown operator" ──► ask again
  │
  ▼
read x and y (ask again if not a number)
  │
  ▼
OPERATIONS[op](x, y) ──division by zero──► "undefined"
  │
  ▼
print result ──► ask for operator again
```
