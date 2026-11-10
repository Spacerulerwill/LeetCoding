class Solution:
    def climbStairs(self, n: int, costs: list[int]) -> int:
        # cases smaller than 3
        dp = [0 for _ in range(n)]
        if n >= 1:
            dp[0] = costs[0] + 1
        if n >= 2:
            dp[1] = min(costs[1] + 4, costs[1] + 1 + dp[0])
        if n >= 3:
            dp[2] = min(costs[2] + 9, costs[2] + 1 + dp[1], costs[2] + 4 + dp[0])
            for i in range(3, n):
                cost_from_jump_one = costs[i] + 1 + dp[i - 1]
                cost_from_jump_two = costs[i] + 4 + dp[i - 2]
                cost_from_jump_three = costs[i] + 9 + dp[i - 3]
                dp[i] = min(
                    cost_from_jump_one, cost_from_jump_two, cost_from_jump_three
                )
        return dp[-1]


if __name__ == "__main__":
    solution = Solution()
    assert solution.climbStairs(4, [1, 2, 3, 4]) == 13
    assert solution.climbStairs(4, [5, 1, 6, 2]) == 11
    assert solution.climbStairs(3, [9, 8, 3]) == 12
    assert solution.climbStairs(1, [9]) == 10
