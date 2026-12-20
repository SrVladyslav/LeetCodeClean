import pytest

from easy.invert_binary_tree import invert_tree
from helpers.trees import to_tree_node


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([], []),
    ],
)
def test_invert_tree(root, expected):
    assert invert_tree(to_tree_node(root)) == to_tree_node(expected)
