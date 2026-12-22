from collections import Counter
from itertools import islice


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values())
        distinct_characters = len(counts)
        if k >= distinct_characters:
            return 0
        to_remove = distinct_characters - k
        return sum(islice(counts, to_remove))


if __name__ == "__main__":
    solution = Solution()
    assert solution.minDeletion("abc", 2) == 1
    assert solution.minDeletion("aabb", 2) == 0
    assert solution.minDeletion("yyyzz", 1) == 2
    assert solution.minDeletion("uxyhf", 7) == 0
