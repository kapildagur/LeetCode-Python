class Solution:
    def isValid(self, s: str) -> bool:
        st: list[str] = []
        parenthese_mapping = {')': '(', '}': '{', ']': '['}

        for c in s:
            if c not in parenthese_mapping:
                st.append(c)
            elif not st or parenthese_mapping[c] != st.pop():
                return False

        return not st


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    s = '()'

    exp = True

    res = sol.isValid(s)

    assert res is exp, (s, exp, res)

    # Test 2
    s = '()[]{}'

    exp = True

    res = sol.isValid(s)

    assert res is exp, (s, exp, res)

    # Test 3
    s = '(]'

    exp = False

    res = sol.isValid(s)

    assert res is exp, (s, exp, res)

    # Test 4
    s = '([])'

    exp = True

    res = sol.isValid(s)

    assert res is exp, (s, exp, res)

    # Test 5
    s = '([)]'

    exp = False

    res = sol.isValid(s)

    assert res is exp, (s, exp, res)
