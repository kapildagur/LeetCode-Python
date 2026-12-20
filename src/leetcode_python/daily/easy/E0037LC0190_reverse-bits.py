class Solution:
    def reverseBits(self, n: int) -> int:
        reversed_bit = 0

        for _ in range(32):
            reversed_bit <<= 1
            reversed_bit |= n & 1
            n >>= 1

        return reversed_bit


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    n = 43261596

    exp = 964176192

    res = sol.reverseBits(n)

    assert res == exp, (n, exp, res)

    # Test 2
    n = 2147483644

    exp = 1073741822

    res = sol.reverseBits(n)

    assert res == exp, (n, exp, res)
