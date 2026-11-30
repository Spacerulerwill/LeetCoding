class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = []

        def backtrack(i: int, current: list[int]):
            if i == len(nums):
                result.append(current)
                return
            num = nums[i]
            save_i = i
            while i < n:
                if i == n - 1 or nums[i] != nums[i + 1]:
                    break
                else:
                    i += 1
            new = []
            count = i - save_i + 1
            for _ in range(count + 1):
                backtrack(i + 1, current + new)
                new.append(num)

        backtrack(0, [])
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.subsetsWithDup([1, 2, 2, 3])
