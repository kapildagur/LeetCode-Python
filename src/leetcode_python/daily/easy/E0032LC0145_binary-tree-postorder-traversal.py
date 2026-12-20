from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        visits: list[int] = []

        def post_order(root: TreeNode | None) -> None:
            if root is None:
                return

            post_order(root.left)
            post_order(root.right)
            visits.append(root.val)

        post_order(root)

        return visits


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [1, None, 2, 3]

    root = list_to_tree(values)

    exp = [3, 2, 1]

    res = sol.postorderTraversal(root)

    assert res == exp, (values, root, exp, res)

    # Test 2
    values: list[int | None] = [1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9]

    root = list_to_tree(values)

    exp = [4, 6, 7, 5, 2, 9, 8, 3, 1]

    res = sol.postorderTraversal(root)

    assert res == exp, (values, root, exp, res)

    # Test 3
    values: list[int | None] = []

    root = list_to_tree(values)

    exp = []

    res = sol.postorderTraversal(root)

    assert res == exp, (values, root, exp, res)

    # Test 4
    values: list[int | None] = [1]

    root = list_to_tree(values)

    exp = [1]

    res = sol.postorderTraversal(root)

    assert res == exp, (values, root, exp, res)
