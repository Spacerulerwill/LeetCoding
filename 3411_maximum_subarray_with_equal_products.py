from math import prod, gcd, lcm


class Solution:
    def maxLength(self, nums: list[int]) -> int:
        _max = 0
        n = len(nums)
        for i in range(n):
            for j in range(i, n):
                subarray = nums[i : j + 1]
                if prod(subarray) == gcd(*subarray) * lcm(*subarray):
                    _max = max(_max, len(subarray))
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.maxLength([1, 2, 1, 2, 1, 1, 1]) == 5
