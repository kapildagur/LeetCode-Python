class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(haystack)
        m = len(needle)

        for i in range(n - m + 1):
            j = 0

            while j < m and haystack[i + j] == needle[j]:
                j += 1

            if j == m:
                return i

        return -1


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    haystack = 'sadbutsad'
    needle = 'sad'

    exp = 0

    res = sol.strStr(haystack, needle)

    assert res == exp, (haystack, needle, exp, res)

    # Test 2
    haystack = 'leetcode'
    needle = 'leeto'

    exp = -1

    res = sol.strStr(haystack, needle)

    assert res == exp, (haystack, needle, exp, res)
