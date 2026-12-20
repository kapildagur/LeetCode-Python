ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


class Solution:
    def romanToInt(self, s: str) -> int:
        total = prev = 0

        for ch in reversed(s):
            curr = ROMAN[ch]
            total += -curr if curr < prev else curr
            prev = curr

        return total


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    s = 'III'

    exp = 3

    res = sol.romanToInt(s)

    assert res == exp, (s, exp, res)

    # Test 2
    s = 'LVIII'

    exp = 58

    res = sol.romanToInt(s)

    assert res == exp, (s, exp, res)

    # Test 3
    s = 'MCMXCIV'

    exp = 1994

    res = sol.romanToInt(s)

    assert res == exp, (s, exp, res)
