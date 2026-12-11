class Solution:
    def canJump(self, nums: list[int]) -> bool:
        furthest = 0
        for idx, num in enumerate(nums):
            if idx > furthest:
                return False
            if idx + num > furthest:
                furthest = idx + num
        return True


if __name__ == "__main__":
    solution = Solution()
    assert solution.canJump([2, 3, 1, 1, 4]) == True
    assert solution.canJump([3, 2, 1, 0, 4]) == False
