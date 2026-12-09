# this problem needs to be solved in O(n) time with O(1) space.
# this means we cannot use any EXTRA space
# but we can use the input array itself
# we must reorder the elements in a way such that we can find the first missing positive

# for n elements, the first missing positive cannot be greater than n + 1 due to the pigeonhole principle
# if we have n distinct elements and atleast one is greater than n, then atleast 1 is missing in the range 1-n
# that is our candidate for first missing positive

# any element 'i' where i < n + 1 will go at index i - 1
# any other element <= 0 or > n will be set to 0 as a sentinel value
# after reordering, upon finding the first 0, it's index + 1 will be the first missing positives
class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:

        # first pass filter out unimportant numbers
        n = len(nums)
        for i in range(n):
            if nums[i] < 1 or nums[i] > n:
                nums[i] = -1
        for i in range(n):
            while True:
                num = nums[i]
                if num == -1:
                    break
                if num == i + 1:
                    break
                # handles duplicate
                if nums[num - 1] == nums[i]:
                    nums[i] = -1
                    break
                nums[i], nums[num - 1] = nums[num - 1], nums[i]

        for i, num in enumerate(nums):
            if num == -1:
                return i + 1
        else:
            return n + 1


if __name__ == "__main__":
    solution = Solution()
    assert solution.firstMissingPositive([1, 2, 0]) == 3
    assert solution.firstMissingPositive([3, 4, -1, 1]) == 2
    assert solution.firstMissingPositive([7, 8, 9, 11, 12]) == 1
    assert solution.firstMissingPositive([1]) == 2
    assert solution.firstMissingPositive([100000, 3, 4000, 2, 15, 1, 99999]) == 4
    assert solution.firstMissingPositive([1, 1]) == 2
