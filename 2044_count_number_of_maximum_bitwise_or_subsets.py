class Solution:
    def countMaxOrSubsets(self, nums: list[int]) -> int:
        # the subset with the biggest bitwise or is the array itself
        def bitwise_or_of_list(nums: list[int]) -> int:
            bitwise_or = 0
            for num in nums:
                bitwise_or |= num
            return bitwise_or

        maximum_bitwise_or = bitwise_or_of_list(nums)

        # subsets without duplicates
        result = 0
        n = len(nums)

        def backtrack(i: int = 0, current_or: int = 0):
            nonlocal result
            if i == n:
                if current_or == maximum_bitwise_or:
                    result += 1
                return
            backtrack(i + 1, current_or)
            backtrack(i + 1, current_or | nums[i])

        backtrack()
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.countMaxOrSubsets([3, 1]) == 2
    assert solution.countMaxOrSubsets([2, 2, 2]) == 7
    assert solution.countMaxOrSubsets([3, 2, 1, 5]) == 6
