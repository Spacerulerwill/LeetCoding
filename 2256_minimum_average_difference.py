class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0] * n
        running_total = 0
        for i in range(n):
            num = nums[i]
            running_total += num
            prefix[i] = running_total

        current_min = float("inf")
        min_index = 0
        for i in range(n):
            _prefix = 0 if i == 0 else prefix[i - 1]
            avg_before = (_prefix + nums[i]) // (i + 1)
            if i == n - 1:
                avg_after = 0
            else:
                avg_after = (prefix[-1] - prefix[i]) // (n - i - 1)
            absolute_diff = abs(avg_after - avg_before)
            if absolute_diff < current_min:
                min_index = i
                current_min = absolute_diff
        return min_index


if __name__ == "__main__":
    solution = Solution()
    assert solution.minimumAverageDifference([2, 5, 3, 9, 5, 3]) == 3
    assert solution.minimumAverageDifference([0]) == 0
