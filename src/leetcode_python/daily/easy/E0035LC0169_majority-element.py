class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = nums[0]
        count = 0

        for num in nums:
            if count == 0:
                candidate = num

            count += 1 if num == candidate else -1

        return candidate


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [3, 2, 3]

    exp = 3

    res = sol.majorityElement(nums)

    assert res == exp, (nums, exp, res)

    # Test 2
    nums = [2, 2, 1, 1, 1, 2, 2]

    exp = 2

    res = sol.majorityElement(nums)

    assert res == exp, (nums, exp, res)
