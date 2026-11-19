from collections import Counter


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        _max = 0
        i = 0
        j = 0
        seen = Counter()
        while j < len(s):
            new_char = s[j]
            if new_char in seen:
                # increment i, until we no longer have any instances of this character, removing characters along the way
                while seen[new_char] > 0:
                    seen[s[i]] -= 1
                    if seen[s[i]] == 0:
                        del seen[s[i]]
                    i += 1
                del seen[new_char]
            seen[new_char] += 1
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
