class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}

        max_length = 0
        start = 0

        for i, char in enumerate(s):
            if char in last_seen and last_seen[char] >= start:
                start = last_seen[char] + 1

            last_seen[char] = i
            max_length = max(max_length, i - start + 1)

        return max_length


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    s = 'abcabcbb'

    exp = 3

    res = sol.lengthOfLongestSubstring(s)

    assert res == exp, (s, exp, res)

    # Test 2
    s = 'bbbbb'

    exp = 1

    res = sol.lengthOfLongestSubstring(s)

    assert res == exp, (s, exp, res)

    # Test 3
    s = 'pwwkew'

    exp = 3

    res = sol.lengthOfLongestSubstring(s)

    assert res == exp, (s, exp, res)
