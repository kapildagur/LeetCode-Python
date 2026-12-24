class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        low, high = 0, len(nums)

        while low < high:
            m = (low + high) // 2

            if nums[m] < target:
                low = m + 1
            else:
                high = m

        return low


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [1, 3, 5, 6]
    target = 5

    exp = 2

    res = sol.searchInsert(nums, target)

    assert res == exp, (nums, target, exp, res)

    # Test 2
    nums = [1, 3, 5, 6]
    target = 2

    exp = 1

    res = sol.searchInsert(nums, target)

    assert res == exp, (nums, target, exp, res)

    # Test 3
    nums = [1, 3, 5, 6]
    target = 7

    exp = 4

    res = sol.searchInsert(nums, target)

    assert res == exp, (nums, target, exp, res)
