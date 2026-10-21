class Solution:
    def hammingWeight(self, n: int) -> int:
        one_bits = 0
        while n > 0:
            one_bits += (n & 1)
            n >>= 1
        return one_bits

if __name__ == "__main__":
    solution = Solution()
    assert solution.hammingWeight(11) == 3
    assert solution.hammingWeight(128) == 1
    assert solution.hammingWeight(2147483645) == 30
