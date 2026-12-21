"""
Python Calculator
A simple command-line calculator for +, -, * and /.
"""

# Each operator is linked to a small function (lambda) that does the math
OPERATIONS = {
    '+': lambda x, y: x + y,
    '-': lambda x, y: x - y,
    '*': lambda x, y: x * y,
    '/': lambda x, y: x / y,
}


def read_number(prompt):
    # Keep asking until the user types a valid number
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Please enter a number.')


def main():
    print('Operators: + - * /   (q to quit)')
    while True:
        op = input('op or q: ').strip()
        if op == 'q':
            break
        if op not in OPERATIONS:
            print('Unknown operator. Use + - * /')
            continue

        x = read_number('x: ')
        y = read_number('y: ')

        try:
            print(OPERATIONS[op](x, y))
        except ZeroDivisionError:
            print('undefined')


if __name__ == '__main__':
    main()
