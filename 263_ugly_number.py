class Solution:
    def isUgly(self, n: int) -> bool:
        if n == 0:
            return False
        for num in [2, 3, 5]:
            while n % num == 0:
                n //= num
        return n == 1


if __name__ == "__main__":
    solution = Solution()
    assert solution.isUgly(6) == True
    assert solution.isUgly(1) == True
    assert solution.isUgly(14) == False
    assert solution.isUgly(0) == False
