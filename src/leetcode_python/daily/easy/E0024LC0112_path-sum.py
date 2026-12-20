from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False

        if not root.left and not root.right:
            return root.val == targetSum

        return self.hasPathSum(root.left, targetSum - root.val) or self.hasPathSum(
            root.right, targetSum - root.val
        )


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]
    targetSum = 22
    root = list_to_tree(values)

    exp = True

    res = sol.hasPathSum(root, targetSum)

    assert res is exp, (values, targetSum, exp, res)

    # Test 2
    values: list[int | None] = [1, 2, 3]
    targetSum = 5
    root = list_to_tree(values)

    exp = False

    res = sol.hasPathSum(root, targetSum)

    assert res is exp, (values, targetSum, exp, res)

    # Test 3
    values: list[int | None] = []
    targetSum = 0
    root = list_to_tree(values)

    exp = False

    res = sol.hasPathSum(root, targetSum)

    assert res is exp, (values, targetSum, exp, res)
