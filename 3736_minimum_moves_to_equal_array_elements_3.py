class Solution:
    def minMoves(self, nums: list[int]) -> int:
        _max = max(nums)
        return sum(_max - num for num in nums)


if __name__ == "__main__":
    solution = Solution()
    assert solution.minMoves([2, 1, 3]) == 3
    assert solution.minMoves([4, 4, 5]) == 2
