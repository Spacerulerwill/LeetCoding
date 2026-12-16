class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        dp = []
        rows = len(triangle)
        for row in triangle:
            dp.append([0] * len(row))
        for idx, num in enumerate(triangle[-1]):
            dp[-1][idx] = num

        for r in range(rows - 1, 0, -1):
            row = triangle[r]
            cols = len(row)
            for col in range(cols - 1):
                dp[r - 1][col] = triangle[r - 1][col] + min(dp[r][col], dp[r][col + 1])

        return dp[0][0]


if __name__ == "__main__":
    solution = Solution()
    assert solution.minimumTotal([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11
    assert solution.minimumTotal([[-10]]) == -10
