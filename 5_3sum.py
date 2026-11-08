class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums.sort()
        n = len(nums)
        i = 0
        while i <= n - 3:
            low = i + 1
            high = n - 1
            while low < high:
                sum = nums[i] + nums[low] + nums[high]
                if sum == 0:
                    result.append([nums[i], nums[low], nums[high]])

                    # increase low until we at a new number - avoids duplicates
                    cur = nums[low]
                    while low < n and nums[low] == cur:
                        low += 1

                    # decrease high until we at a new number - avoids duplicates
                    cur = nums[high]
                    while high >= 0 and nums[high] == cur:
                        high -= 1
                elif sum > 0:
                    high -= 1
                else:
                    low += 1

            # increase i until we are at a new number to avoid duplicates
            cur = nums[i]
            while i < n and nums[i] == cur:
                i += 1
        return result

    def bruteForceThreeSum(self, nums: list[int]) -> list[list[int]]:
        result = set()
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if nums[i] + nums[j] + nums[k] == 0:
                        result.add(tuple(sorted([nums[i], nums[j], nums[k]])))
        return list(list(triplet) for triplet in result)


def check_3sum_result(nums: list[int], expected: list[int]):
    from collections import Counter

    solution = Solution()
    actual = solution.threeSum(nums)
    a = [tuple(sorted(triplet)) for triplet in actual]
    b = [tuple(sorted(triplet)) for triplet in expected]
    assert Counter(a) == Counter(b)


if __name__ == "__main__":
    check_3sum_result([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]])
    check_3sum_result([0, 1, 1], [])
    check_3sum_result([0, 0, 0], [[0, 0, 0]])
    check_3sum_result([1, 2, 0, 1, 0, 0, 0, 0], [[0, 0, 0]])
