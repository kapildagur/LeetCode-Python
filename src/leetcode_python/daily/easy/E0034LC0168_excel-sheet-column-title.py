class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res: list[str] = []

        while columnNumber:
            columnNumber -= 1
            remainder = columnNumber % 26
            res.append(chr(ord('A') + remainder))
            columnNumber //= 26

        return ''.join(reversed(res))


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    columnNumber = 1

    exp = 'A'

    res = sol.convertToTitle(columnNumber)

    assert res == exp, (columnNumber, exp, res)

    # Test 2
    columnNumber = 28

    exp = 'AB'

    res = sol.convertToTitle(columnNumber)

    assert res == exp, (columnNumber, exp, res)

    # Test 3
    columnNumber = 701

    exp = 'ZY'

    res = sol.convertToTitle(columnNumber)

    assert res == exp, (columnNumber, exp, res)
