from collections import Counter


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_sum = []
        running_sum = 0
        # we assume that zero has been seen once, the start of the array
        seen = Counter({0: 1})
        for num in nums:
            running_sum += num
            prefix_sum.append(running_sum)
        result = 0
        for num in prefix_sum:
            if num - k in seen:
                result += seen[num - k]
            seen[num] += 1
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.subarraySum([1, 1, 1], 2) == 2
    assert solution.subarraySum([1, 2, 3], 3) == 2
    assert solution.subarraySum([1], 0) == 0
    assert solution.subarraySum([1, -1, 0], 0) == 3
