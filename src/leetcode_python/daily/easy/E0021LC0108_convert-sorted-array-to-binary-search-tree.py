from leetcode_python.utils.binary_tree import TreeNode, tree_to_list


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:

        def build(left: int, right: int) -> TreeNode | None:
            if left > right:
                return None

            mid = left + (right - left) // 2

            root = TreeNode(nums[mid])

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(nums) - 1)


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [-10, -3, 0, 5, 9]

    exp: list[int | None] = [0, -10, 5, None, -3, None, 9]

    res = tree_to_list(sol.sortedArrayToBST(nums))

    assert res == exp, (nums, exp, res)

    # Test 2
    nums = [1, 3]

    exp = [1, None, 3]

    res = tree_to_list(sol.sortedArrayToBST(nums))

    assert res == exp, (nums, exp, res)
