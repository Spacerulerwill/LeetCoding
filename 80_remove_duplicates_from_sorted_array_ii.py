class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        if nums[0] == nums[1]:
            i = 2
            j = 2
        else:
            i = 1
            j = 1
        while j < n:
            if nums[j] != nums[j - 1]:
                if j == n - 1:
                    nums[i] = nums[j]
                    i += 1
                    j += 1
                elif nums[j] == nums[j + 1]:
                    nums[i] = nums[j]
                    nums[i + 1] = nums[j]
                    i += 2
                    j += 2
                else:
                    nums[i] = nums[j]
                    i += 1
                    j += 1
            else:
                j += 1
        return i


if __name__ == "__main__":
    solution = Solution()
    solution.removeDuplicates([0, 0, 1, 1, 1, 1, 2, 3, 3])
