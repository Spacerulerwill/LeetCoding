class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        nums.sort(key=lambda x: abs(x))
        half = len(nums) // 2
        second_half = sum(nums[i] * nums[i] for i in range(half, len(nums)))
        first_half = sum(nums[i] * nums[i] for i in range(0, half))
        return second_half - first_half


if __name__ == "__main__":
    solution = Solution()
    assert solution.maxAlternatingSum([1, -1, 2, -2, 3, -3]) == 16
    assert solution.maxAlternatingSum([1, 2, 3]) == 12
