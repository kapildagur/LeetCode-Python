class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        l = 0
        i = len(s) - 1

        while s[i].isspace():
            i -= 1

        while i >= 0 and s[i].isalnum():
            l += 1
            i -= 1

        return l


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    s = 'Hello World'

    exp = 5

    res = sol.lengthOfLastWord(s)

    assert res == exp, (s, exp, res)

    # Test 2
    s = '   fly me   to   the moon  '

    exp = 4

    res = sol.lengthOfLastWord(s)

    assert res == exp, (s, exp, res)

    # Test 3
    s = 'luffy is still joyboy'

    exp = 6

    res = sol.lengthOfLastWord(s)

    assert res == exp, (s, exp, res)
