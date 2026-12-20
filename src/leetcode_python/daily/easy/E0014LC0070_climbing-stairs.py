class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1
        for _ in range(n):
            a, b = b, a + b
        return a


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    n = 2

    exp = 2

    res = sol.climbStairs(n)

    assert res == exp, (n, exp, res)

    # Test 2
    n = 3

    exp = 3

    res = sol.climbStairs(n)

    assert res == exp, (n, exp, res)
