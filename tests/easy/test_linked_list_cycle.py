import pytest

from easy.linked_list_cycle import has_cycle
from helpers.linked_lists import to_linked_list_with_cycle


@pytest.mark.parametrize(
    ("head", "pos", "expected"),
    [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], -1, False),
        ([1], -1, False),
        ([1], 0, True),
        ([1, 2], 0, True),
    ],
)
def test_has_cycle(head, pos, expected):
    assert has_cycle(to_linked_list_with_cycle(head, pos)) is expected
