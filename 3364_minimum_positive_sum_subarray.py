from itertools import islice


class Solution:
    # time complexity of O((r-l) * n)
    # use prefix sums to enable efficient range sum calculation
    # brute force all possible sliding windows
    def minimumSumSubarray(self, nums: list[int], l: int, r: int) -> int:
        # generate sliding window for every subarray length l - 1
        prefix_sums = []
        running_sum = 0
        for num in nums:
            running_sum += num
            prefix_sums.append(running_sum)

        def get_sum_of_range(left: int, right: int) -> int:
            if left == 0:
                return prefix_sums[right]
            return prefix_sums[right] - prefix_sums[left - 1]

        result = -1
        for i in range(l, r + 1):
            for idx, num in enumerate(islice(nums, len(nums) - i + 1)):
                _sum = get_sum_of_range(idx, idx + i - 1)
                if _sum > 0 and (result == -1 or _sum < result):
                    result = _sum
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.minimumSumSubarray([3, -2, 1, 4], 2, 3) == 1
    assert solution.minimumSumSubarray([-2, 2, -3, 1], 2, 3) == -1
    assert solution.minimumSumSubarray([1, 2, 3, 4], 2, 4) == 3
