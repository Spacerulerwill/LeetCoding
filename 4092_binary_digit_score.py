class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        s1 = a.bit_count()
        s2 = b.bit_count()
        if s1 >= s2:
            return s1 * s2
        else:
            return s2 // s1


if __name__ == "__main__":
    solution = Solution()
    assert solution.calculateScore(14, 6) == 6
    assert solution.calculateScore(5, 15) == 2
    assert solution.calculateScore(10, 12) == 4
