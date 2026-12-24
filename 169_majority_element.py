from itertools import islice


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        candidate = nums[0]
        count = 1
        for num in islice(nums, 1, n):
            if count == 0:
                candidate = num

            if num == candidate:
                count += 1
            else:
                count -= 1
        return candidate


if __name__ == "__main__":
    solution = Solution()
    assert solution.majorityElement([3, 2, 3]) == 3
    assert solution.majorityElement([2, 2, 1, 1, 1, 2, 2]) == 2
