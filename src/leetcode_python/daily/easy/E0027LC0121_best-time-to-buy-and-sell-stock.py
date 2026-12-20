class Solution:
    def maxProfit(self, prices: list[int]) -> float:
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price
        return max_profit


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    prices = [7, 1, 5, 3, 6, 4]

    exp = 5

    res = sol.maxProfit(prices)

    assert res == exp, (prices, exp, res)

    # Test 2
    prices = [7, 6, 4, 3, 1]

    exp = 0

    res = sol.maxProfit(prices)

    assert res == exp, (prices, exp, res)
