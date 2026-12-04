def add(a, b):
    return a + b


def test_add():
    assert add(2, 3) == 5


import pytest


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


def test_divide():
    assert divide(10, 2) == 5


def test_not_equal():
    assert add(2, 2) != 5


def test_in_list():
    assert 3 in [1, 2, 3]


def test_float_comparison():
    assert 0.1 + 0.2 == pytest.approx(0.3)


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (0, 0, 0),
        (-5, 5, 0),
        (100, 250, 350),
    ],
)
def test_add_parametrized(a, b, expected):
    assert add(a, b) == expected