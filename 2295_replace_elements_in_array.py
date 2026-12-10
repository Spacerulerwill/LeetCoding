class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # store indices of all elements
        indices = {}
        for idx, num in enumerate(nums):
            indices[num] = idx
        for value, replacement in operations:
            index = indices[value]
            nums[index] = replacement
            del indices[value]
            indices[replacement] = index
        return nums


if __name__ == "__main__":
    solution = Solution()
    assert solution.arrayChange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]) == [3, 2, 7, 1]
    assert solution.arrayChange([1, 2], [[1, 3], [2, 1], [3, 2]]) == [2, 1]
