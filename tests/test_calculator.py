
import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)
def test_simple_interest_examples():
    assert calculate_simple_interest(1000, 5, 2) == pytest.approx(100.0)
    assert calculate_simple_interest(1500, 4.5, 3) == pytest.approx(1500 * 4.5 * 3 / 100)


def test_simple_interest_with_zeros():
    assert calculate_simple_interest(0, 5, 2) == pytest.approx(0.0)
    assert calculate_simple_interest(1000, 0, 2) == pytest.approx(0.0)
    assert calculate_simple_interest(1000, 5, 0) == pytest.approx(0.0)


def test_simple_interest_negative_values_raise():
    with pytest.raises(ValueError):
        calculate_simple_interest(-1000, 5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, -5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, 5, -2)
def test_compound_interest_examples():
    assert calculate_compound_interest(1000, 5, 2, n=1) == pytest.approx(1000 * (1 + 0.05) ** 2)
    expected = 1500 * (1 + 4.0 / (100 * 4)) ** (4 * 1)
    assert calculate_compound_interest(1500, 4.0, 1, n=4) == pytest.approx(expected)
def test_compound_interest_with_zeros():
    assert calculate_compound_interest(0, 5, 2, n=1) == pytest.approx(0.0)
    assert calculate_compound_interest(1000, 0, 5, n=12) == pytest.approx(1000.0)
    assert calculate_compound_interest(1000, 5, 0, n=2) == pytest.approx(1000.0)


def test_compound_interest_invalid_arguments_raise():
    with pytest.raises(ValueError):
        calculate_compound_interest(-1000, 5, 2, n=1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, -5, 2, n=1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, -2, n=1)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=-4)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=1.5)
def test_calculate_tax_examples():
    assert calculate_tax(1000, 10) == pytest.approx(100.0)
    assert calculate_tax(250.5, 7.2) == pytest.approx(250.5 * 7.2 / 100)


def test_calculate_tax_with_zeros_and_boundaries():
    assert calculate_tax(0, 10) == pytest.approx(0.0)
    assert calculate_tax(1000, 0) == pytest.approx(0.0)
    assert calculate_tax(500, 100) == pytest.approx(500.0)


def test_calculate_tax_invalid_values_raise():
    with pytest.raises(ValueError):
        calculate_tax(-100, 10)
    with pytest.raises(ValueError):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError):
        calculate_tax(1000, 150)