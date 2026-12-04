class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n1 = len(word1)
        n2 = len(word2)

        # dp grid
        dp = [[0 for _ in range(n1 + 1)] for _ in range(n2 + 1)]

        # top row
        for col in range(1, n1 + 1):
            dp[0][col] = col

        for row in range(1, n2 + 1):
            dp[row][0] = row

        for row in range(1, n2 + 1):
            for col in range(1, n1 + 1):
                if word1[col - 1] == word2[row - 1]:
                    dp[row][col] = dp[row - 1][col - 1]
                else:
                    dp[row][col] = (
                        min(dp[row - 1][col], dp[row][col - 1], dp[row - 1][col - 1])
                        + 1
                    )
        return dp[n2][n1]


if __name__ == "__main__":
    solution = Solution()
    assert solution.minDistance("horse", "ros") == 3
    assert solution.minDistance("intention", "execution") == 5
    assert solution.minDistance("", "") == 0
    assert solution.minDistance("", "a") == 1
    assert solution.minDistance("a", "aa") == 1
    assert (
        solution.minDistance(
            "pneumonoultramicroscopicsilicovolcanoconiosis", "ultramicroscopically"
        )
        == 27
    )
