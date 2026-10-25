class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxSubarraySum = float("-inf")
        runningSum = 0

        for num in nums:
            if runningSum < 0:
                runningSum = num
            else:
                runningSum += num
            maxSubarraySum = max(maxSubarraySum, runningSum)

        return maxSubarraySum


if __name__ == "__main__":
    solution = Solution()
    assert solution.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert solution.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert solution.maxSubArray([1]) == 1
