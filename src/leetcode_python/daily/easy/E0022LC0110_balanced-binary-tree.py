from leetcode_python.utils.binary_tree import TreeNode, list_to_tree


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:

        def height(node: TreeNode | None) -> int:
            if node is None:
                return 0

            left_height = height(node.left)
            if left_height == -1:
                return -1

            right_height = height(node.right)
            if right_height == -1:
                return -1

            if abs(left_height - right_height) > 1:
                return -1

            return 1 + max(left_height, right_height)

        return height(root) != -1


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values: list[int | None] = [3, 9, 20, None, None, 15, 7]

    root = list_to_tree(values)

    exp = True

    res = sol.isBalanced(root)

    assert res is exp, (values, exp, res)

    # Test 2
    values: list[int | None] = [1, 2, 2, 3, 3, None, None, 4, 4]

    root = list_to_tree(values)

    exp = False

    res = sol.isBalanced(root)

    assert res is exp, (values, exp, res)

    # Test 3
    values: list[int | None] = []

    root = list_to_tree(values)

    exp = True

    res = sol.isBalanced(root)

    assert res is exp, (values, exp, res)
