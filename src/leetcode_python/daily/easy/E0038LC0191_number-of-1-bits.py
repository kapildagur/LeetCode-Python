# # APPROACH: Check LSB using bitwise AND (&), then right-shift (>>) by 1.
# # TC: O(log n)
# # SC: O(1)

# class Solution:
#     def hammingWeight(self, n: int) -> int:
#         bit_count = 0

#         while n:
#             if n & 1:
#                 bit_count += 1

#             n >>= 1

#         return bit_count


# APPROACH: Remove the rightmost set bit using n & (n - 1).(Optimized)
# TC: O(K), K = number of set bits.
# SC: O(1)


class Solution:
    def hammingWeight(self, n: int) -> int:
        """
        n     = 101100\n
        n - 1 = 101011\n
                ------\n
        AND   = 101000
        """
        bit_count = 0

        while n:
            n &= n - 1
            bit_count += 1

        return bit_count


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    n = 11

    exp = 3

    res = sol.hammingWeight(n)

    assert res == exp, (n, exp, res)

    # Test 2
    n = 128

    exp = 1

    res = sol.hammingWeight(n)

    assert res == exp, (n, exp, res)

    # Test 3
    n = 2147483645

    exp = 30

    res = sol.hammingWeight(n)

    assert res == exp, (n, exp, res)
