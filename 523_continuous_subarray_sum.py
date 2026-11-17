class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        # prefix sums mod k
        prefix_sums_mod_k = [0]
        running_sum = 0
        for num in nums:
            running_sum += num
            prefix_sums_mod_k.append(running_sum % k)

        seen = {}
        for idx, num in enumerate(prefix_sums_mod_k):
            # check we have seen this remainder before
            # and they are atleast 2 places apart

            if num in seen:
                if idx - seen[num] >= 2:
                    return True
            else:
                seen[num] = idx
        return False


if __name__ == "__main__":
    solution = Solution()
    assert solution.checkSubarraySum([23, 2, 4, 6, 7], 6) == True
    assert solution.checkSubarraySum([23, 2, 6, 4, 7], 6) == True
    assert solution.checkSubarraySum([23, 2, 6, 4, 7], 13) == False
    assert solution.checkSubarraySum([5, 0, 0, 0], 3) == True
