"""Tests for calculator module."""

import math
import pytest

from src.calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    factorial,
    fibonacci,
    gcd,
    lcm,
    is_prime,
    mean,
    median,
    standard_deviation,
)


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -2) == -3

    def test_mixed(self):
        assert add(-1, 1) == 0

    def test_zeros(self):
        assert add(0, 0) == 0

    def test_floats(self):
        assert add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_positive(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2

    def test_zeros(self):
        assert subtract(0, 0) == 0


class TestMultiply:
    def test_positive(self):
        assert multiply(3, 4) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0

    def test_negatives(self):
        assert multiply(-2, -3) == 6

    def test_mixed(self):
        assert multiply(-2, 3) == -6


class TestDivide:
    def test_exact(self):
        assert divide(10, 2) == 5.0

    def test_fractional(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


class TestPower:
    def test_positive_exponent(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(5) == 120
        assert factorial(1) == 1

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            factorial(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            factorial(3.5)


class TestFibonacci:
    def test_base_cases(self):
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1

    def test_sequence(self):
        assert fibonacci(5) == 5
        assert fibonacci(10) == 55

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            fibonacci(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            fibonacci(3.5)


class TestGcd:
    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_common_factor(self):
        assert gcd(12, 8) == 4

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_with_zero(self):
        assert gcd(0, 5) == 5

    def test_negatives(self):
        assert gcd(-12, 8) == 4

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integers"):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_with_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0


class TestIsPrime:
    def test_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True
        assert is_prime(13) is True
        assert is_prime(29) is True

    def test_not_prime(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(25) is False
        assert is_prime(15) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            is_prime(3.5)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single(self):
        assert mean([7]) == 7.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([42]) == 42

    def test_unsorted_input(self):
        assert median([5, 1, 3]) == 3

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_identical_values(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            standard_deviation([])
