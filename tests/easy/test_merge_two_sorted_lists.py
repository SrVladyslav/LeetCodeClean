import pytest

from easy.merge_two_sorted_lists import merge_two_lists
from helpers.linked_lists import to_linked_list


@pytest.mark.parametrize(
    ("list1", "list2", "expected"),
    [
        ([], [1], [1]),
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
    ],
)
def test_merge_two_lists(list1, list2, expected):
    merged = merge_two_lists(list1=to_linked_list(list1), list2=to_linked_list(list2))
    assert merged.to_list() == expected


def test_merge_two_empty_lists():
    assert merge_two_lists(list1=to_linked_list([]), list2=to_linked_list([])) is None
