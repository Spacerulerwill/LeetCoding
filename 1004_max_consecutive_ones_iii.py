class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        copy = nums[:]
        i = 0
        j = 0
        n = len(nums)
        _max = 0
        while j < n:
            # if its a one, we can expand the window freely
            if nums[j] == 1:
                j += 1
            # if is a zero
            elif nums[j] == 0:
                # we can expand if we have some left to flip
                if k > 0:
                    nums[j] = 1
                    j += 1
                    k -= 1
                # otherwise we have no choice but to move i to the left
                else:
                    # if its a one, that was flipped from a zero
                    if nums[i] == 1 and copy[i] == 0:
                        nums[i] = 0
                        k += 1
                    if k == 0 and i == j:
                        j += 1
                    i += 1
            _max = max(_max, j - i)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestOnes([0, 0, 1, 1, 1, 0, 0], 0) == 3
    assert solution.longestOnes([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
    assert (
        solution.longestOnes(
            [0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3
        )
        == 10
    )
