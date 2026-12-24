from leetcode_python.utils.binary_tree import (
    TreeNode,
    list_to_tree,
)


# NAIVE APPROCH...(DFS)
# TC: O(N)
# SC: O(H)
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        # Base Condition...
        if root is None:
            return []

        # Holds traversal result...
        result: list[int] = []
        if root.left is not None:
            result += self.inorderTraversal(root.left)

        result += [root.val]

        if root.right is not None:
            result += self.inorderTraversal(root.right)

        return result


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [1, None, 2, 3]
    root = list_to_tree(values)

    exp = [1, 3, 2]

    res = sol.inorderTraversal(root)

    assert res == exp, (values, exp, res)

    # Test 2
    values: list[int | None] = [1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9]
    root = list_to_tree(values)

    exp = [4, 2, 6, 5, 7, 1, 3, 9, 8]

    res = sol.inorderTraversal(root)

    assert res == exp, (values, exp, res)

    # Test 3
    values: list[int | None] = []
    root = list_to_tree(values)

    exp = []

    res = sol.inorderTraversal(root)

    assert res == exp, (values, exp, res)
