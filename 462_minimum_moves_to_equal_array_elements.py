class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        n = len(nums)
        half = n // 2
        nums.sort()
        if n % 2 == 0:
            median = (nums[half - 1] + nums[half]) // 2
        else:
            median = nums[half]
        return sum(abs(num - median) for num in nums)


if __name__ == "__main__":
    solution = Solution()
    assert solution.minMoves2([1, 2, 3]) == 2
    assert solution.minMoves2([1, 10, 2, 9]) == 16
