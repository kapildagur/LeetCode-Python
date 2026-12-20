class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0

        for num in nums:
            if num != val:
                nums[k] = num
                k += 1

        return k


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [3, 2, 2, 3]
    val = 3

    exp = 2

    res = sol.removeElement(nums, val)

    assert res == exp, (nums, val, exp, res)

    # Test 2
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    val = 2

    exp = 5

    res = sol.removeElement(nums, val)

    assert res == exp, (nums, val, exp, res)
