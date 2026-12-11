class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [[0 for _ in range(amount + 1)] for _ in range(len(coins))]
        # just in case
        coins.sort()
        smallest_coin = coins[0]
        # set the top row
        for r in range(amount + 1):
            if r % smallest_coin == 0:
                dp[0][r] = r // smallest_coin
            else:
                dp[0][r] = -1

        for row in range(1, len(coins)):
            for col in range(1, amount + 1):
                amount = col
                coin = coins[row]

                # this will be the minimum always
                if amount % coin == 0:
                    dp[row][col] = amount // coin
                    continue

                # if the coin denomination is bigger than our amount, use the same amount as the one without this coin
                if amount < coin:
                    dp[row][col] = dp[row - 1][col]
                    continue

                values = []
                for coin_idx in range(row, -1, -1):
                    coin = coins[coin_idx]
                    subtracted = amount - coin
                    if subtracted >= 0:
                        if dp[row][subtracted] != -1:
                            values.append(dp[row][subtracted])

                if len(values) == 0:
                    dp[row][col] = -1
                else:
                    dp[row][col] = min(values) + 1

        return dp[-1][-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.coinChange([1, 2, 5], 11))
    print(solution.coinChange([1, 2], 3))
    print(solution.coinChange([186, 419, 83, 408], 6249))
