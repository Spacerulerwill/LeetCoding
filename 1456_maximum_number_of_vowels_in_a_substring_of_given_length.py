from collections import Counter
from itertools import islice


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        if len(s) == 1:
            return 1
        i = 0
        j = k
        n = len(s)
        vowels = {"a", "e", "i", "o", "u"}
        counter = Counter(chr for chr in islice(s, i, j) if chr in vowels)
        total = sum(counter.values())
        _max = total
        while j < n:
            if s[i] in vowels and s[i] in counter:
                counter[s[i]] -= 1
                if counter[s[i]] == 0:
                    del counter[s[i]]
                total -= 1
            i += 1
            if s[j] in vowels:
                counter[s[j]] += 1
                total += 1
            j += 1
            _max = max(_max, total)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.maxVowels("abciiidef", 3) == 3
    assert solution.maxVowels("aeiou", 2) == 2
    assert solution.maxVowels("leetcode", 3) == 2
    assert solution.maxVowels("a", 1) == 1
    assert solution.maxVowels("ibpbhixfiouhdljnjfflpapptrxgcomvnb", 33) == 7
