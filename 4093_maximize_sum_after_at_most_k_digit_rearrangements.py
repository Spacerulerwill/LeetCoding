class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        n = len(nums)

        # create mapping of num to rearranged to make biggest possible num
        mapping = {}
        for num in nums:
            rearranged = int("".join(sorted(str(num), reverse=True)))
            mapping[num] = rearranged

        # sort by the biggest difference from rearranging
        sorted_nums = sorted(
            nums, reverse=True, key=lambda num: abs(num - mapping[num])
        )

        _sum = 0
        for num in sorted_nums:
            rearranged
            if k > 0:
                rearranged = mapping[num]
                if rearranged != num:
                    _sum += rearranged
                    k -= 1
                    continue
            _sum += num

        return _sum


if __name__ == "__main__":
    solution = Solution()
    assert solution.maximizeSum([123, 45], 1) == 366
    assert solution.maximizeSum([102, 90, 14], 2) == 341
    assert solution.maximizeSum([26, 6, 37, 41, 27, 29], 2) == 274
