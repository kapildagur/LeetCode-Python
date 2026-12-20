class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        single_number = 0

        for num in nums:
            single_number ^= num

        return single_number


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [2, 2, 1]

    exp = 1

    res = sol.singleNumber(nums)

    assert res == exp, (nums, exp, res)

    # Test 2
    nums = [4, 1, 2, 1, 2]

    exp = 4

    res = sol.singleNumber(nums)

    assert res == exp, (nums, exp, res)

    # Test 3
    nums = [1]

    exp = 1

    res = sol.singleNumber(nums)

    assert res == exp, (nums, exp, res)
