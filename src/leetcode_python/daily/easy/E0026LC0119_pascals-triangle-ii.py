class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        result = [[1] * (i + 1) for i in range(rowIndex + 1)]

        for i in range(2, rowIndex + 1):
            for j in range(1, i):
                result[i][j] = result[i - 1][j - 1] + result[i - 1][j]

        return result[rowIndex][:]


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    rowIndex = 3

    exp = [1, 3, 3, 1]

    res = sol.getRow(rowIndex)

    assert exp == res, (rowIndex, exp, res)

    # Test 2
    rowIndex = 0

    exp = [1]

    res = sol.getRow(rowIndex)

    assert exp == res, (rowIndex, exp, res)

    # Test 3
    rowIndex = 1

    exp = [1, 1]

    res = sol.getRow(rowIndex)

    assert exp == res, (rowIndex, exp, res)
