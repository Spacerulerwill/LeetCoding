class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1 = len(text1)
        n2 = len(text2)

        dp = [[0 for _ in range(n1)] for _ in range(n2)]

        # fill in base cases first row and first col
        count = 0
        for col in range(n1):
            if text1[col] == text2[0]:
                count = 1
            dp[0][col] = count

        count = 0
        for row in range(n2):
            if text2[row] == text1[0]:
                count = 1
            dp[row][0] = count

        for row in range(1, n2):
            for col in range(1, n1):
                if text1[col] == text2[row]:
                    dp[row][col] = dp[row - 1][col - 1] + 1
                else:
                    dp[row][col] = max(dp[row][col - 1], dp[row - 1][col])
        return dp[-1][-1]


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestCommonSubsequence("dabc", "fabc") == 3
    assert solution.longestCommonSubsequence("abcde", "ace") == 3
    assert solution.longestCommonSubsequence("bl", "yby") == 1
    assert solution.longestCommonSubsequence("psnw", "voszh") == 1
    assert solution.longestCommonSubsequence("bsbininm", "jmjkbkjkv") == 1
    assert solution.longestCommonSubsequence("abcba", "abcbcba") == 5
