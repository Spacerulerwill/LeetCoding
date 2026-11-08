class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        low = 0
        high = len(numbers) - 1

        while True:
            sum = numbers[low] + numbers[high]
            if sum == target:
                return [low + 1, high + 1]
            if sum > target:
                high -= 1
            elif sum < target:
                low += 1


if __name__ == "__main__":
    solution = Solution()
    assert solution.twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert solution.twoSum([2, 3, 4], 6) == [1, 3]
    assert solution.twoSum([-1, 0], -1) == [1, 2]
