class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        m = len(needle)

        if m == 0:
            return 0

        lps = self._prefix_function(needle)
        matched = 0

        for i, ch in enumerate(haystack):
            while matched > 0 and ch != needle[matched]:
                matched = lps[matched - 1]

            if ch == needle[matched]:
                matched += 1

            if matched == m:
                return i - m + 1

        return -1

    @staticmethod
    def _prefix_function(pattern: str) -> list[int]:
        lps = [0] * len(pattern)
        length = 0

        for i in range(1, len(pattern)):
            while length > 0 and pattern[i] != pattern[length]:
                length = lps[length - 1]

            if pattern[i] == pattern[length]:
                length += 1

            lps[i] = length

        return lps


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

    # Test 3: a mismatch after a partial match resumes from the prefix table
    haystack = 'aaab'
    needle = 'aab'

    exp = 1

    res = sol.strStr(haystack, needle)

    assert res == exp, (haystack, needle, exp, res)
