from collections import Counter


class Solution:
    def sumCounts(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)
        for i in range(n):
            counter = Counter()
            for j in range(i, n):
                counter[nums[j]] += 1
                distinct = len(counter)
                total += distinct * distinct
        return total


if __name__ == "__main__":
    solution = Solution()
    assert solution.sumCounts([1, 2, 1]) == 15
    assert solution.sumCounts([1, 1]) == 15
