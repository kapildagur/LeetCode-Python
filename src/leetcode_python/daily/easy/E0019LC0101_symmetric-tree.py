from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    @staticmethod
    def check_symmetric(lhs: TreeNode | None, rhs: TreeNode | None) -> bool:
        if not lhs and not rhs:
            return True
        if not lhs or not rhs:
            return False

        return (
            lhs.val == rhs.val
            and Solution.check_symmetric(lhs.left, rhs.right)  # Outer Child Compare
            and Solution.check_symmetric(lhs.right, rhs.left)  # Inner Child Compare
        )

    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        return self.check_symmetric(root.left, root.right)


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [1, 2, 2, 3, 4, 4, 3]

    root = list_to_tree(values)

    exp = True

    res = sol.isSymmetric(root)

    assert res is exp, (values, exp, res)

    # Test 2
    values: list[int | None] = [1, 2, 2, None, 3, None, 3]

    root = list_to_tree(values)

    exp = False

    res = sol.isSymmetric(root)

    assert res is exp, (values, exp, res)
