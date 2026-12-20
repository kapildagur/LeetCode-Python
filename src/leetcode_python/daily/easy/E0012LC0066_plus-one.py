class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    digits = [1, 2, 3]

    exp = [1, 2, 4]

    res = sol.plusOne(digits)

    assert res == exp, (digits, exp, res)

    # Test 2
    digits = [4, 3, 2, 1]

    exp = [4, 3, 2, 2]

    res = sol.plusOne(digits)

    assert res == exp, (digits, exp, res)

    # Test 3
    digits = [9]

    exp = [1, 0]

    res = sol.plusOne(digits)

    assert res == exp, (digits, exp, res)
