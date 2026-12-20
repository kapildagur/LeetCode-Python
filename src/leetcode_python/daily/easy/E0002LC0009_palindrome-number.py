class Solution:
    def isPalindrome(self, x: int) -> bool:
        reverse_number = 0
        number = x

        # Negative number can't be palindrome
        if number < 0:
            return False

        while number:
            reverse_number = reverse_number * 10 + number % 10
            number //= 10

        return reverse_number == x


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    x = 121

    exp = True

    res = sol.isPalindrome(x)

    assert res is exp, (x, exp, res)

    # Test 2
    x = -121

    exp = False

    res = sol.isPalindrome(x)

    assert res is exp, (x, exp, res)

    # Test 3
    x = 10

    exp = False

    res = sol.isPalindrome(x)

    assert res is exp, (x, exp, res)
