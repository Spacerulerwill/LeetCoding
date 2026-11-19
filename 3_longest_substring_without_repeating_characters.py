class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        _max = 0
        i = 0
        j = 0
        last_seen = {}
        while j < len(s):
            new_char = s[j]
            if new_char in last_seen and last_seen[new_char] >= i:
                i = last_seen[new_char] + 1
            last_seen[new_char] = j
            j += 1
            _max = max(_max, j - i)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.lengthOfLongestSubstring("abcabcbb") == 3
    assert solution.lengthOfLongestSubstring("bbbbb") == 1
    assert solution.lengthOfLongestSubstring("pwwkew") == 3
    assert solution.lengthOfLongestSubstring("ccbbcc") == 2
    assert solution.lengthOfLongestSubstring("S") == 1
    assert solution.lengthOfLongestSubstring("1R1T7") == 4
    assert solution.lengthOfLongestSubstring("baaabca") == 3
