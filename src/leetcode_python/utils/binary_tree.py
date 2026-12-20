from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def list_to_tree(values: list[int | None]) -> TreeNode | None:
    """
    Convert a level-order Python list into a binary tree.

    None represents a missing node.
    """

    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])

    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        # Left child
        if index < len(values):
            if values[index] is not None:
                node.left = TreeNode(values[index])
                queue.append(node.left)

            index += 1

        # Right child
        if index < len(values):
            if values[index] is not None:
                node.right = TreeNode(values[index])
                queue.append(node.right)

            index += 1

    return root


def tree_to_list(root: TreeNode | None) -> list[int | None]:
    """
    Convert a binary tree into a level-order Python list.

    Trailing None values are removed.
    """

    if root is None:
        return []

    result: list[int | None] = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node is None:
            result.append(None)
            continue

        result.append(node.val)

        queue.append(node.left)
        queue.append(node.right)

    # Remove unnecessary trailing None values
    while result and result[-1] is None:
        result.pop()

    return result


def assert_tree(received: TreeNode | None, expected: list[int | None]) -> None:
    """Assert that a binary tree matches its expected representation."""

    actual = tree_to_list(received)

    assert actual == expected, f'\nExpected: {expected}\nReceived: {actual}'
