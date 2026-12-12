from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)
        return abs(nums[-1]) * abs(nums[-2]) * 10**5


if __name__ == "__main__":
    solution = Solution()
    solution.maxProduct([-5, 7, 0])
    assert solution.maxProduct([-5, 7, 0]) == 3500000
    assert solution.maxProduct([-4, -2, -1, -3]) == 1200000
    assert solution.maxProduct([0, 10, 0]) == 0
