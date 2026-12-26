import pytest

from easy.maximum_depth_of_binary_tree import max_depth
from helpers.trees import to_tree_node


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
        ([], 0),
        ([0], 1),
        ([1, 2, None, 3, None, 4], 4),
    ],
)
def test_max_depth(root, expected):
    assert max_depth(to_tree_node(root)) == expected
