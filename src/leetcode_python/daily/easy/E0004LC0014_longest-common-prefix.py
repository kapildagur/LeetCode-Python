class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ''

        first = strs[0]

        for i, ch in enumerate(first):
            for word in strs[1:]:
                if i >= len(word) or word[i] != ch:
                    return first[:i]

        return first


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    strs = ['flower', 'flow', 'flight']

    exp = 'fl'

    res = sol.longestCommonPrefix(strs)

    assert res == exp, (strs, exp, res)

    # Test 2
    strs = ['dog', 'racecar', 'car']

    exp = ''

    res = sol.longestCommonPrefix(strs)

    assert res == exp, (strs, exp, res)
