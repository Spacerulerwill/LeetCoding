from typing import Optional


class Solution:
    def longestMonotonicSubarray(self, nums: list[int]) -> int:
        # base case for single item array
        n = len(nums)
        if n == 1:
            return 1

        def compare(first: int, second: int) -> Optional[bool]:
            return None if first == second else first > second

        first = nums[0]
        second = nums[1]
        increasing = compare(first, second)

        _max = 1
        current_length = 1
        for i in range(n - 1):
            current = nums[i]
            next = nums[i + 1]

            new_increasing = compare(current, next)

            # if we changed state, reset current_length
            if new_increasing != increasing:
                current_length = 2
            elif new_increasing is not None:
                current_length += 1
            _max = max(_max, current_length)

            increasing = new_increasing
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestMonotonicSubarray([1, 4, 3, 3, 2]) == 2
    assert solution.longestMonotonicSubarray([1, 1, 5]) == 2
    assert solution.longestMonotonicSubarray([3, 3, 3, 3]) == 1
    assert solution.longestMonotonicSubarray([3, 2, 1]) == 3
