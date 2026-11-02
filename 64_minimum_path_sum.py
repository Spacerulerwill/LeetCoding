class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [[0 for _ in range(cols)] for _ in range(rows)]

        # starting at the exit, the path sum is the node itself
        dp[rows - 1][cols - 1] = grid[rows - 1][cols - 1]

        # for the horizontal row its just the running sum from right to left
        for col in range(cols - 2, -1, -1):
            dp[rows - 1][col] = dp[rows - 1][col + 1] + grid[rows - 1][col]

        # vertical row is running sum bottom to top
        for row in range(rows - 2, -1, -1):
            dp[row][cols - 1] = dp[row + 1][cols - 1] + grid[row][cols - 1]

        for row in range(rows - 2, -1, -1):
            for col in range(cols - 2, -1, -1):
                dp[row][col] = grid[row][col] + min(dp[row + 1][col], dp[row][col + 1])

        return dp[0][0]


if __name__ == "__main__":
    solution = Solution()
    assert solution.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert solution.minPathSum([[1, 2, 3], [4, 5, 6]]) == 12
