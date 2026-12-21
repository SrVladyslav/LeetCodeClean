---
name: create-test
description: Create a pytest test file for a LeetCode exercise in this repo, from the problem's examples or text. Use when the user asks to "create/write/add a test for <problem>", gives Input/Output examples for an exercise, or has a new solution in easy/, medium/ or hard/ without a test.
argument-hint: <difficulty> <problem-slug> [examples or problem text]
---

# create-test

Write the pytest file for one exercise, following the repo's house style. Write the **test file only**.

## Inputs

- Difficulty: `easy`, `medium` or `hard`.
- Problem slug (the LeetCode URL slug with `_` instead of `-`, e.g. `binary_search`).
- Examples (Input/Output) and/or the problem text.

If the solution file `<difficulty>/<slug>.py` exists, read it: take the function name(s) and parameter names from its signature, and the examples from its `[TEXT]` docstring when the user did not give any. If the user gave examples, use those.

## File and naming

- Path: `tests/<difficulty>/test_<slug>.py` (e.g. `easy/binary_search.py` -> `tests/easy/test_binary_search.py`).
- Test function: `test_<function_name>` (e.g. `test_two_sum`, `test_is_valid`).
- Import the function directly: `from easy.<slug> import <function_name>`. The repo root is on pytest's `pythonpath`, so there are no `__init__.py` files in `tests/`; do not create any.

## Keep it simple

- One `@pytest.mark.parametrize(("arg1", "arg2", "expected"), [...])` and one test function.
- Cases: every example from the problem, plus 0-2 cheap edge cases (empty input, single element, no-answer case such as `-1` or `False`).
- No fixtures, classes, comments or docstrings.
- Names in the parametrize tuple match the solution's parameter names, with `expected` last.
- Call with keyword arguments when the function has 2+ parameters (`two_sum(nums=nums, target=target)`); a single parameter may be positional.
- Assertion: `== expected`; use `is expected` when the function returns a bool.
- Extra non-parametrized tests only when a case needs a different assertion (e.g. `is None`).
- Several solution variants in the same file (e.g. `max_profit`, `max_profit_2`): import all and stack a second decorator above the first:

  ```python
  @pytest.mark.parametrize("solution", [max_profit, max_profit_2])
  @pytest.mark.parametrize(("prices", "expected"), [...])
  def test_max_profit(solution, prices, expected):
      assert solution(prices=prices) == expected
  ```

- Layout: `import pytest`, blank line, first-party imports (`easy.*` / `medium.*` / `hard.*`, then `helpers.*`), two blank lines, then the decorator.

Reference (`tests/easy/test_two_sum.py`):

```python
import pytest

from easy.two_sum import two_sum


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([], 5, [-1, -1]),
    ],
)
def test_two_sum(nums, target, expected):
    assert two_sum(nums=nums, target=target) == expected
```

## Helpers

Use `helpers/` for structures that cannot be written as plain Python values. Parametrize with plain lists and build the structure inside the test.

- **Linked lists** (`helpers.linked_lists`): `to_linked_list(items)` builds a list, `ListNode.to_list()` reads it back.
  - Compare with `result.to_list() == expected`.
  - If the result can be `None`, test that in a separate `is None` test.
  - Reference: `tests/easy/test_merge_two_sorted_lists.py`.

  ```python
  def test_merge_two_lists(list1, list2, expected):
      merged = merge_two_lists(list1=to_linked_list(list1), list2=to_linked_list(list2))
      assert merged.to_list() == expected
  ```

- **Binary trees** (`helpers.trees`): `to_tree_node(items)` builds a tree from a LeetCode level-order list (`None` = missing node; `[]` gives `None`). `TreeNode.__eq__` compares structure, so compare trees directly.
  - Reference: `tests/easy/test_invert_binary_tree.py`.

  ```python
  def test_invert_tree(root, expected):
      assert invert_tree(to_tree_node(root)) == to_tree_node(expected)
  ```

- **Anything else the helpers cannot build** (e.g. a linked list with a cycle): build the nodes inline in the test with `ListNode` / `TreeNode` from `helpers`. If the same builder would clearly be reused, tell the user and suggest adding it to `helpers/`; do not add it yourself.
- Solutions and tests must use the same node class, so import it from `helpers`, not a local copy.

## Verify

1. `uv run pytest tests/<difficulty>/test_<slug>.py -v`
2. `uv run ruff check --fix .` then `uv run ruff format .` (CI runs `ruff check`, `ruff format --check` and `pytest`).

If the solution file does not exist yet, the test is expected to fail on import: say so, and do not create the solution.

## Rules

- Do not edit solutions, `README.md` or `helpers/`, and do not add dependencies.
- Do not commit or push; the user does that with `scripts/push.sh`.
- Finish by reporting the test file path and the cases it covers, plus the pytest/ruff result.
