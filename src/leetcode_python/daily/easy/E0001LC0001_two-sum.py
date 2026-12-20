class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}

        for i, num in enumerate(nums):
            inverse: int = target - num

            if inverse in seen:
                return [seen[inverse], i]

            seen[num] = i

        return []


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums = [2, 7, 11, 15]
    target = 9

    exp = [0, 1]

    res = sol.twoSum(nums, target)

    assert res == exp, (nums, target, exp, res)

    # Test 2
    nums = [3, 2, 4]
    target = 6

    exp = [1, 2]

    res = sol.twoSum(nums, target)

    assert res == exp, (nums, target, exp, res)

    # Test 3
    nums = [3, 3]
    target = 6

    exp = [0, 1]

    res = sol.twoSum(nums, target)

    assert res == exp, (nums, target, exp, res)
