class Solution:
    def minMoves(self, nums: list[int]) -> int:
        _min = min(nums)
        return sum(num - _min for num in nums)


if __name__ == "__main__":
    solution = Solution()
    assert solution.minMoves([1, 2, 3]) == 3
    assert solution.minMoves([1, 1, 1]) == 0
