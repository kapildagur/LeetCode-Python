from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        if root.left is None:
            return 1 + self.minDepth(root.right)

        if root.right is None:
            return 1 + self.minDepth(root.left)

        return 1 + min(self.minDepth(root.left), self.minDepth(root.right))


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [3, 9, 20, None, None, 15, 7]
    root = list_to_tree(values)

    exp = 2

    res = sol.minDepth(root)

    assert res == exp, (values, exp, res)

    # Test 2
    values: list[int | None] = [2, None, 3, None, 4, None, 5, None, 6]
    root = list_to_tree(values)

    exp = 5

    res = sol.minDepth(root)

    assert res == exp, (values, exp, res)
