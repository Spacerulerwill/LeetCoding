class Solution:
    def canAliceWin(self, n: int) -> bool:
        aliceTurn = True
        toRemove = 10
        while n >= toRemove:
            n -= toRemove
            toRemove -= 1
            aliceTurn = not aliceTurn
        return not aliceTurn


if __name__ == "__main__":
    solution = Solution()
    assert solution.canAliceWin(12) == True
    assert solution.canAliceWin(1) == False
