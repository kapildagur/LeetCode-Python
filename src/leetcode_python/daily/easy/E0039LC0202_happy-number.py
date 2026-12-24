class Solution:
    def isHappy(self, n: int) -> bool:
        slow: int = n
        fast: int = self._next(n)

        while fast != 1 and slow != fast:
            slow = self._next(slow)
            fast = self._next(self._next(fast))

        return fast == 1

    @staticmethod
    def _next(num: int) -> int:
        total: int = 0

        while num:
            num, digit = divmod(num, 10)
            total += digit * digit

        return total


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    n = 19

    exp = True

    res = sol.isHappy(n)

    assert res == exp, (n, exp, res)

    # Test 2
    n = 2

    exp = False

    res = sol.isHappy(n)

    assert res == exp, (n, exp, res)

    # Test 3
    n = 1

    exp = True

    res = sol.isHappy(n)

    assert res == exp, (n, exp, res)

    # Test 4
    n = 7

    exp = True

    res = sol.isHappy(n)

    assert res == exp, (n, exp, res)

    # Test 5
    n = 116

    exp = False

    res = sol.isHappy(n)

    assert res == exp, (n, exp, res)

    # Test 6
    n = 2147483647

    exp = False

    res = sol.isHappy(n)

    assert res == exp, (n, exp, res)
