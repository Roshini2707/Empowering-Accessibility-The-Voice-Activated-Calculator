import math

# Helper Functions for square, cube, square root, and cube root
def square(numbers):
    try:
        num = float(numbers[0])
        return num ** 2  # Square the number
    except ValueError:
        return "Invalid input for square operation."

def cube(numbers):
    try:
        num = float(numbers[0])
        return num ** 3  # Cube the number
    except ValueError:
        return "Invalid input for cube operation."

def find_sqrt(numbers):
    try:
        num = float(numbers[0])
        return round(math.sqrt(num), 3)  # Square root of the number
    except ValueError:
        return "Invalid input for square root operation."

import math

# Cube root function
def cube_root(numbers):
    try:
        num = float(numbers[0])
        return round(num ** (1/3), 3)  # Cube root should be num raised to the power of 1/3
    except ValueError:
        return "Invalid input for cube root operation."



def power(numbers):
    try:
        base = float(numbers[0])
        exponent = float(numbers[1])
        return base ** exponent
    except ValueError:
        return "Invalid input for power operation."
