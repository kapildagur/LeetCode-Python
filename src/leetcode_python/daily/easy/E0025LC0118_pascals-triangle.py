class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result: list[list[int]] = []

        for i in range(numRows):
            row = [1] * (i + 1)

            for j in range(1, i):
                row[j] = result[i - 1][j - 1] + result[i - 1][j]

            result.append(row)

        return result


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    numRows = 5

    exp = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]

    res = sol.generate(numRows)

    assert exp == res, (numRows, exp, res)

    # Test 2
    numRows = 1

    exp = [[1]]

    res = sol.generate(numRows)

    assert exp == res, (numRows, exp, res)
