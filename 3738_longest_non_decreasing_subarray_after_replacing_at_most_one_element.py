class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3:
            return n

        # prefix sums
        prefix = [0] * n
        running = 0
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                running += 1
                prefix[i] = running
            else:
                prefix[i] = running + 1
                running = 0

        # suffix sums
        suffix = [0] * n
        running = 0
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                running += 1
                suffix[i] = running
            else:
                suffix[i] = running + 1
                running = 0

        _max = 0
        for idx, (pre, suf) in enumerate(zip(prefix, suffix)):
            if idx == 0:
                _max = max(_max, suf + 1)
                continue

            if idx == n - 1:
                _max = max(_max, pre + 1)
                continue

            # we don't care man...
            if nums[idx] >= nums[idx - 1] and nums[idx] <= nums[idx + 1]:
                continue

            # this is always possible
            _max = max(_max, suf + 1)
            _max = max(_max, pre + 1)

            # try and connect from
            if nums[idx - 1] <= nums[idx + 1]:
                _max = max(_max, suf + pre + 1)
                continue

        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestSubarray([1, 2, 3, 1, 2]) == 4
    assert solution.longestSubarray([2, 2, 2, 2, 2]) == 5
    assert solution.longestSubarray([7, 1, -8]) == 2
    assert solution.longestSubarray([3, -4, -2]) == 3
