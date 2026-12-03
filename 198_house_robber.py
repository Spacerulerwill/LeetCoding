class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        # for each position i in dp, dp[i] is the max amount of money made robbign when you reach that house
        dp = [0 for _ in range(n)]
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, n):
            # at each position, you either rob the current house and take dp[i-2], or take dp[i-1] and don't rob the current house
            dp[i] = max(nums[i] + dp[i - 2], dp[i - 1])
        return max(dp)


if __name__ == "__main__":
    solution = Solution()
    assert solution.rob([1, 2, 3, 1]) == 4
    assert solution.rob([2, 7, 9, 3, 1]) == 12
    assert solution.rob([0]) == 0
    assert solution.rob([1, 3, 1, 3, 100]) == 103
