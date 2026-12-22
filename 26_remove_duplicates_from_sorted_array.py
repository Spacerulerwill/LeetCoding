class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 1
        n = len(nums)
        for j in range(1, n):
            if nums[j] != nums[j - 1]:
                nums[i] = nums[j]
                i += 1
        return i


def check(nums: list[int], expected: list[int]):
    solution = Solution()
    k = solution.removeDuplicates(nums)
    assert nums[:k] == expected


if __name__ == "__main__":
    solution = Solution()
    check([1, 1, 2], [1, 2])
    check([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], [0, 1, 2, 3, 4])
