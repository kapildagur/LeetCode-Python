from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        visits: list[int] = []

        def pre_order(root: TreeNode | None) -> None:
            if root is None:
                return

            visits.append(root.val)
            pre_order(root.left)
            pre_order(root.right)

        pre_order(root)

        return visits


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [1, None, 2, 3]

    root = list_to_tree(values)

    exp = [1, 2, 3]

    res = sol.preorderTraversal(root)

    assert res == exp, (values, root, exp, res)

    # Test 2
    values: list[int | None] = [1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9]

    root = list_to_tree(values)

    exp = [1, 2, 4, 5, 6, 7, 3, 8, 9]

    res = sol.preorderTraversal(root)

    assert res == exp, (values, root, exp, res)

    # Test 3
    values: list[int | None] = []

    root = list_to_tree(values)

    exp = []

    res = sol.preorderTraversal(root)

    assert res == exp, (values, root, exp, res)

    # Test 4
    values: list[int | None] = [1]

    root = list_to_tree(values)

    exp = [1]

    res = sol.preorderTraversal(root)

    assert res == exp, (values, root, exp, res)
