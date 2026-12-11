class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # using infinirty for impossible amounts
        dp = [[0 for _ in range(amount + 1)] for _ in range(len(coins))]
        # just in case
        coins.sort()
        smallest_coin = coins[0]
        # set the top row
        for c in range(amount + 1):
            if c % smallest_coin == 0:
                dp[0][c] = c // smallest_coin
            else:
                dp[0][c] = float("inf")

        for row in range(1, len(coins)):
            for col in range(1, amount + 1):
                amount = col
                coin = coins[row]

                # this will be the minimum always
                if amount % coin == 0:
                    dp[row][col] = amount // coin
                    continue

                # if the coin denomination is bigger than our amount, we can't use any of this coin. 1 single coin is too big.
                # no choice but use the coin combination above us (the one exlcuding this coin)
                if amount < coin:
                    dp[row][col] = dp[row - 1][col]
                    continue

                # if we use the coin, we add 1 plus the minimum required to get our total - this coin using all the coins up to now
                use_coin = 1 + dp[row][col - coin]
                # skipping means we use the minimum to get our total but not using this new extra coin
                skip_coin = dp[row - 1][col]
                # minimum of them both
                dp[row][col] = min(use_coin, skip_coin)

        if dp[-1][-1] == float("inf"):
            return -1
        else:
            return dp[-1][-1]


if __name__ == "__main__":
    solution = Solution()
    assert solution.coinChange([1, 2, 5], 11) == 3
    assert solution.coinChange([1, 2], 3) == 2
    assert solution.coinChange([186, 419, 83, 408], 6249) == 20
