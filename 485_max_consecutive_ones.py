class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        _max = 0
        current = 0
        for num in nums:
            if num == 1:
                current += 1
            else:
                current = 0
            _max = max(_max, current)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
    assert solution.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
