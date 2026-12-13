from ledger import split
import pytest

def test_split_even():
    assert split(20, 2) == 10.0
    assert split(50, 5) == 10.0
    assert split(120, 4) == 30.0
    assert split(0, 3) == 0.0
    assert split(15.50, 2) == 7.75


def test_split_uneven():
    assert round(split(10, 3), 2) == 3.33
    assert round(split(100, 3), 2) == 33.33
    assert round(split(20, 3), 2) == 6.67
    assert round(split(1, 3), 2) == 0.33
    assert round(split(50, 6), 2) == 8.33

def test_split_invalid():
    with pytest.raises(ValueError):
        split(20, 0)
    with pytest.raises(ValueError):
        split(0, 0)
    with pytest.raises(ValueError):
        split(-10, 2)
    with pytest.raises(ValueError):
        split(-5.50, 4)
    with pytest.raises(ValueError):
        split(20, -2)


def test_split_type_error():
    with pytest.raises(TypeError):
        split("cat", 2)
    with pytest.raises(TypeError):
        split(20, "dog")
    with pytest.raises(TypeError):
        split("cat", "dog")
    with pytest.raises(TypeError):
        split("10", 2)
    with pytest.raises(TypeError):
        split(20, "3")
    with pytest.raises(TypeError):
        split(None, 2)
    with pytest.raises(TypeError):
        split(20, None)