from calc import add, multiply


def test_multiply_positive():
    assert multiply(3, 4) == 12


def test_multiply_zero():
    assert multiply(0, 5) == 0
    assert multiply(5, 0) == 0
    assert multiply(0, 0) == 0


def test_multiply_negative():
    assert multiply(-3, 4) == -12
    assert multiply(-3, -4) == 12


def test_multiply_identity():
    assert multiply(1, 7) == 7
    assert multiply(7, 1) == 7


def test_multiply_float():
    assert multiply(2.5, 4) == 10.0
