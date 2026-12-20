class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    s = 'A man, a plan, a canal: Panama'

    exp = True

    res = sol.isPalindrome(s)

    assert res is exp, (s, exp, res)

    # Test 2
    s = 'race a car'

    exp = False

    res = sol.isPalindrome(s)

    assert res is exp, (s, exp, res)

    # Test 3
    s = ' '

    exp = True

    res = sol.isPalindrome(s)

    assert res is exp, (s, exp, res)
