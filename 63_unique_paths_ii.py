class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])

        if rows < 2 or cols < 2:
            return 0 if any(any(col == 1 for col in row) for row in obstacleGrid) else 1

        dp = [[0 for _ in range(cols)] for _ in range(rows)]
        for col in range(cols - 1, -1, -1):
            if obstacleGrid[rows - 1][col] == 1:
                break
            dp[rows - 1][col] = 1

        for row in range(rows - 1, -1, -1):
            if obstacleGrid[row][cols - 1] == 1:
                break
            dp[row][cols - 1] = 1

        for row in range(rows - 2, -1, -1):
            for col in range(cols - 2, -1, -1):
                if obstacleGrid[row][col] == 1:
                    continue
                dp[row][col] = dp[row + 1][col] + dp[row][col + 1]

        return dp[0][0]


if __name__ == "__main__":
    solution = Solution()
    assert solution.uniquePathsWithObstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert solution.uniquePathsWithObstacles([[0, 1], [0, 0]]) == 1
    assert solution.uniquePathsWithObstacles([[0]]) == 1
    assert solution.uniquePathsWithObstacles([[1]]) == 0
