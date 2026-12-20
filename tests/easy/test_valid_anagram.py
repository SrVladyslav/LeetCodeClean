import pytest

from easy.valid_anagram import is_anagram


@pytest.mark.parametrize(
    ("s", "t", "expected"),
    [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "", False),
    ],
)
def test_is_anagram(s, t, expected):
    assert is_anagram(s=s, t=t) is expected
