from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return 1 + max(left_depth, right_depth)


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [3, 9, 20, None, None, 15, 7]

    root = list_to_tree(values)

    exp = 3

    res = sol.maxDepth(root)

    assert res == exp, (values, exp, res)

    # Test 2
    values = [1, None, 2]

    root = list_to_tree(values)

    exp = 2

    res = sol.maxDepth(root)

    assert res == exp, (values, exp, res)
