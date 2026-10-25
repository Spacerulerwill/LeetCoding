class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for idx, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [idx, seen[complement]]
            seen[num] = idx


def check(nums: list[int], target: int, expected_result: list[int]):
    solution = Solution()
    result = solution.twoSum(nums, target)
    assert sorted(result) == sorted(expected_result)


if __name__ == "__main__":
    solution = Solution()
    check([2, 7, 11, 15], 9, [1, 0])
    check([3, 2, 4], 6, [2, 1])
    check([3, 3], 6, [1, 0])
