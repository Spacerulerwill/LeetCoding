class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        for word in words:
            j = 0
            while j < len(word):
                if s[i] == word[j]:
                    i += 1
                    j += 1
                else:
                    return False

                if i == len(s):
                    return j == len(word)
        return i == len(s)


if __name__ == "__main__":
    solution = Solution()
    assert (
        solution.isPrefixString("iloveleetcode", ["i", "love", "leetcode", "apples"])
        == True
    )
    assert solution.isPrefixString("cccccccccc", ["c", "cc"]) == False
    assert (
        solution.isPrefixString("iloveleetcode", ["apples", "i", "love", "leetcode"])
        == False
    )
