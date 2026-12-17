class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 4:
            return n

        # array of diffs between numbers
        diffs = []
        for i in range(1, n):
            diffs.append(nums[i] - nums[i - 1])

        prefix = [0] * n
        running = 0
        for i in range(n - 1):
            if i > 0 and diffs[i] == diffs[i - 1]:
                running += 1
                prefix[i + 1] = running
            else:
                running += 1
                prefix[i + 1] = running
                running = 1

        suffix = [0] * n
        running = 0
        for i in range(n - 2, -1, -1):
            if i < n - 2 and diffs[i] == diffs[i + 1]:
                running += 1
                suffix[i] = running
            else:
                running += 1
                suffix[i] = running
                running = 1
        _max = 0
        for idx, (pre, suf) in enumerate(zip(prefix, suffix)):
            if idx == 0:
                _max = max(_max, suf + 1)
                continue

            if idx == n - 1:
                _max = max(_max, pre + 1)
                continue

            # we are in the middle of a arithmetic subarray, won't help
            if diffs[idx - 1] == diffs[idx]:
                continue

            # this is always possible
            _max = max(_max, suf + 1)
            _max = max(_max, pre + 1)

            # try and connect from 0, to the whole right of the array
            if idx == 1:
                candidate = (nums[0] + nums[2]) // 2
                left_diff = candidate - nums[0]
                right_diff = nums[2] - candidate
                if left_diff == right_diff and left_diff == diffs[idx + 1]:
                    _max = max(_max, suffix[idx] + 2)
                continue

            # try and connect -1 to the whole left of the array
            if idx == n - 2:
                candidate = (nums[-1] + nums[-3]) // 2
                left_diff = candidate - nums[-3]
                right_diff = nums[-1] - candidate
                if left_diff == right_diff and left_diff == diffs[idx - 2]:
                    _max = max(_max, prefix[idx] + 2)
                continue

            # try joining both sides
            candidate = (nums[idx - 1] + nums[idx + 1]) // 2
            left_diff = candidate - nums[idx - 1]
            right_diff = nums[idx + 1] - candidate
            if left_diff == right_diff:
                new_max = 1
                if left_diff == diffs[idx - 2]:
                    new_max += pre
                else:
                    new_max += 1
                if right_diff == diffs[idx + 1]:
                    new_max += suf
                else:
                    new_max += 1
                _max = max(_max, new_max)
                continue
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestArithmetic([-82, -43, 12]) == 3
    assert solution.longestArithmetic([9, 7, 5, 10, 1]) == 5
    assert solution.longestArithmetic([1, 2, 6, 7]) == 3
    assert solution.longestArithmetic([1, 4, 6]) == 3
    assert solution.longestArithmetic([79734, 13414, 52866, 11223, 46264, 42963]) == 4
    assert (
        solution.longestArithmetic(
            [19334, 19334, 24488, 58213, 19334, 19334, 19334, 19334, 19334, 19334]
        )
        == 7
    )
