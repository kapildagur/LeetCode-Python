class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        slow = 0

        for fast in range(len(nums)):
            if nums[fast] != nums[slow]:
                slow += 1
                nums[slow], nums[fast] = nums[fast], nums[slow]

        return slow + 1


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [1, 1, 2]

    exp = 2

    res = sol.removeDuplicates(nums)

    assert res == exp, (nums, exp, res)

    # Test 2
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

    exp = 5

    res = sol.removeDuplicates(nums)

    assert res == exp, (nums, exp, res)

    # Test 3
    nums = []

    exp = 0

    res = sol.removeDuplicates(nums)

    assert res == exp, (nums, exp, res)
