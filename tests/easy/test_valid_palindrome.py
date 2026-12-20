import pytest

from easy.valid_palindrome import is_palindrome


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("A man, a plan, a canal: Panama", True),
        (" ", True),
        ("race a car", False),
    ],
)
def test_is_palindrome(s, expected):
    assert is_palindrome(s) is expected
