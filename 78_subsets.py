class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums.sort()

        def backtrack(i: int, current: list[int]):
            if i == len(nums):
                result.append(current)
                return
            backtrack(i + 1, current)
            backtrack(i + 1, current + [nums[i]])

        backtrack(0, [])
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.subsets([1, 2, 3]) == [
        [],
        [3],
        [2],
        [2, 3],
        [1],
        [1, 3],
        [1, 2],
        [1, 2, 3],
    ]
    assert solution.subsets([0]) == [[], [0]]
