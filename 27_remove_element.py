class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i = 0
        for num in nums:
            if num == val:
                continue
            nums[i] = num
            i += 1
        return i


def check(nums: list[int], val: int, expected: list[int]):
    solution = Solution()
    k = solution.removeElement(nums, val)
    assert nums[:k] == expected


if __name__ == "__main_-":
    solution = Solution()
    check([3, 2, 2, 3], 3, [2, 2])
    check([0, 1, 2, 2, 3, 0, 4, 2], 2, [0, 1, 3, 0, 4])
