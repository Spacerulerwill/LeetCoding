class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        for c1, c2 in zip(word1, word2):
            result.append(c1)
            result.append(c2)
        n1 = len(word1)
        n2 = len(word2)
        if n2 > n1:
            result.extend(list(word2[n1:]))
        else:
            result.extend(list(word1[n2:]))
        return "".join(result)


if __name__ == "__main__":
    solution = Solution()
    assert solution.mergeAlternately("abc", "pqr") == "apbqcr"
    assert solution.mergeAlternately("ab", "pqrs") == "apbqrs"
    assert solution.mergeAlternately("abcd", "pq") == "apbqcd"
