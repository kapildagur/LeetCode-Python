class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        sheet_number = 0

        for c in columnTitle:
            sheet_number = sheet_number * 26 + (ord(c) - ord('A') + 1)

        return sheet_number


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    columnTitle = 'A'

    exp = 1

    res = sol.titleToNumber(columnTitle)

    assert res == exp, (columnTitle, exp, res)

    # Test 2
    columnTitle = 'AB'

    exp = 28

    res = sol.titleToNumber(columnTitle)

    assert res == exp, (columnTitle, exp, res)

    # Test 3
    columnTitle = 'ZY'

    exp = 701

    res = sol.titleToNumber(columnTitle)

    assert res == exp, (columnTitle, exp, res)
