class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        current = x

        while current > x // current:
            current = (current + x // current) // 2

        return current


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    x = 4

    exp = 2

    res = sol.mySqrt(x)

    assert res == exp, (x, exp, res)

    # Test 2
    x = 8

    exp = 2

    res = sol.mySqrt(x)

    assert res == exp, (x, exp, res)
