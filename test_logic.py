import pytest
from logic import add

def test_add_success():

    # Arrange
    x, y = 10, 5
    expected = 15

    # Act
    result = add(x, y)

    # Assert
    assert result == expected


def test_add_strings_raise_error():
    with pytest.raises(ValueError):
	    add("10", 5)


@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (-1, 1, 0),
    (0, 0, 0),
    (2.5, 2.5, 5.0)
])
def test_add_various_cases(a, b, expected):
    assert add(a, b) == expected
