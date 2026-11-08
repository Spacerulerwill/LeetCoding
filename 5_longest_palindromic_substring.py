class Solution:
    def longestPalindrome(self, s: str) -> str:
        _max = None
        max_len = 0
        n = len(s)

        def check(low: int, high: int):
            nonlocal max_len, _max
            while low >= 0 and high < n:
                if s[low] != s[high]:
                    break
                p_len = high - low + 1
                if p_len > max_len:
                    max_len = p_len
                    _max = s[low : high + 1]
                low -= 1
                high += 1

        for i, char in enumerate(s):
            # odd case
            check(i, i)
            # even length
            if i < n - 1 and s[i + 1] == char:
                check(i, i + 1)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestPalindrome("babad") == "bab"
    assert solution.longestPalindrome("cbbd") == "bb"
    assert solution.longestPalindrome("a") == "a"
