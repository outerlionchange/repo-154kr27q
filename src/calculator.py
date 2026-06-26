"""Mathematical operations and calculations."""

import math


def _validate_numeric(value, name="value"):
    """Raise TypeError if value is not a number."""
    if not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number, got {type(value).__name__}")


def _validate_numeric_list(values):
    """Raise TypeError if values is not a list of numbers."""
    if not isinstance(values, list):
        raise TypeError(f"Expected a list, got {type(values).__name__}")
    for i, v in enumerate(values):
        if not isinstance(v, (int, float)):
            raise TypeError(
                f"All elements must be numbers, got {type(v).__name__} at index {i}"
            )


def add(a, b):
    """Return the sum of two numbers."""
    _validate_numeric(a, "a")
    _validate_numeric(b, "b")
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    _validate_numeric(a, "a")
    _validate_numeric(b, "b")
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    _validate_numeric(a, "a")
    _validate_numeric(b, "b")
    return a * b


def divide(a, b):
    """Return the quotient of two numbers. Raises ValueError on division by zero."""
    _validate_numeric(a, "a")
    _validate_numeric(b, "b")
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base, exponent):
    """Return base raised to the exponent."""
    _validate_numeric(base, "base")
    _validate_numeric(exponent, "exponent")
    return base ** exponent


def factorial(n):
    """Return the factorial of a non-negative integer."""
    if not isinstance(n, int):
        raise TypeError("Factorial requires an integer")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    """Return the nth Fibonacci number (0-indexed)."""
    if not isinstance(n, int):
        raise TypeError("Fibonacci requires an integer")
    if n < 0:
        raise ValueError("Fibonacci is not defined for negative numbers")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def gcd(a, b):
    """Return the greatest common divisor of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("GCD requires integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Return the least common multiple of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("LCM requires integers")
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def is_prime(n):
    """Return True if n is a prime number."""
    if not isinstance(n, int):
        raise TypeError("is_prime requires an integer")
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def mean(numbers):
    """Return the arithmetic mean of a list of numbers."""
    _validate_numeric_list(numbers)
    if not numbers:
        raise ValueError("Cannot compute mean of empty list")
    return sum(numbers) / len(numbers)


def median(numbers):
    """Return the median of a list of numbers."""
    _validate_numeric_list(numbers)
    if not numbers:
        raise ValueError("Cannot compute median of empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def standard_deviation(numbers):
    """Return the population standard deviation of a list of numbers."""
    _validate_numeric_list(numbers)
    if not numbers:
        raise ValueError("Cannot compute standard deviation of empty list")
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)
