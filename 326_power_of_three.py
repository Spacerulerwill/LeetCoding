class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n < 1:
            return False
        # (3**19) is the biggest power of three smaller than 2^31-1
        return (3**19) % n == 0


if __name__ == "__main__":
    solution = Solution()
    assert solution.isPowerOfThree(27)
    assert not solution.isPowerOfThree(0)
    assert not solution.isPowerOfThree(-1)
