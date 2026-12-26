import pytest

from easy.reverse_linked_list import reverse_list
from helpers.linked_lists import to_linked_list


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        ([1, 2], [2, 1]),
        ([1], [1]),
        ([2, 2, -1], [-1, 2, 2]),
    ],
)
def test_reverse_list(head, expected):
    assert reverse_list(to_linked_list(head)).to_list() == expected


def test_reverse_list_empty():
    assert reverse_list(to_linked_list([])) is None
