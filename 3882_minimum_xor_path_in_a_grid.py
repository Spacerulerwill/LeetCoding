class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [[set() for _ in range(cols)] for _ in range(rows)]

        dp[0][0].add(grid[0][0])

        for row in range(rows):
            for col in range(cols):
                for xor in dp[row][col]:
                    if row + 1 < rows:
                        dp[row + 1][col].add(xor ^ grid[row + 1][col])
                    if col + 1 < cols:
                        dp[row][col + 1].add(xor ^ grid[row][col + 1])

        return min(dp[rows - 1][cols - 1])


if __name__ == "__main__":
    solution = Solution()
    assert solution.minCost([[1, 2], [3, 4]]) == 6
    assert solution.minCost([[6, 7], [5, 8]]) == 9
    assert solution.minCost([[2, 7, 5]]) == 0
    assert solution.minCost([[11, 10, 4], [19, 9, 13]]) == 5
