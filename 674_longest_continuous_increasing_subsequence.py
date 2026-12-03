class Solution:
    def findLengthOfLCIS(self, nums: list[int]) -> int:
        _max = 1
        n = len(nums)
        current = 1
        for i in range(1, n):
            if nums[i] > nums[i - 1]:
                current += 1
            else:
                current = 1
            _max = max(_max, current)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.findLengthOfLCIS([1, 3, 5, 4, 7]) == 3
    assert solution.findLengthOfLCIS([2, 2, 2, 2, 2]) == 1
