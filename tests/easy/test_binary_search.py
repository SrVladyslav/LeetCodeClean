import pytest

from easy.binary_search import search


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        ([-1, 0, 3, 5, 9, 12], 9, 4),
        ([-1, 0, 3, 5, 9, 12], 2, -1),
    ],
)
def test_search(nums, target, expected):
    assert search(nums=nums, target=target) == expected
