from calculator import square, cube, is_even
import pytest

def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-17) == 289
    assert square(-6) == 36

def test_zero():
    assert square(0) == 0

def test_cube():
    assert cube(3) == 27
    assert cube(-2) == -8
    assert cube(0) == 0

def test_is_even():
    assert is_even(4) is True
    assert is_even(5) is False
    assert is_even(0) is True
    assert is_even(-3) is False

def test_is_even_type_error():
    with pytest.raises(TypeError):
        is_even("2")