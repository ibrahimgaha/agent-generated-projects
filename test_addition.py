# test_addition.py - pytest suite for addition function
"""Tests for the `add` function defined in addition.py.

Each test verifies that the function correctly returns the sum of two
integers for a variety of positive, zero, and negative inputs.
"""

from addition import add


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_zero_and_positive():
    assert add(0, 5) == 5


def test_add_negative_and_positive():
    assert add(-2, 3) == 1


def test_add_negative_numbers():
    assert add(-2, -3) == -5
