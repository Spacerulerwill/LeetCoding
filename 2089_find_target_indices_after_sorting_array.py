class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        target_count = 0
        smaller_count = 0
        for num in nums:
            if num < target:
                smaller_count += 1
            elif num == target:
                target_count += 1
        return [smaller_count + i for i in range(target_count)]


if __name__ == "__main__":
    solution = Solution()
    assert solution.targetIndices([1, 2, 5, 2, 3], 2) == [1, 2]
    assert solution.targetIndices([1, 2, 5, 2, 3], 3) == [3]
    assert solution.targetIndices([1, 2, 5, 2, 3], 5) == [4]
