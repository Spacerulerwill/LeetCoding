class Solution:
    def hIndex(self, citations: list[int]) -> int:
        _max = 0
        citations.sort(reverse=True)
        running = 0
        atleast = {}
        for citation in citations:
            running += 1
            atleast[citation] = running
        for atleast, count in atleast.items():
            _max = max(_max, min(atleast, count))
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.hIndex([3, 0, 6, 1, 5]) == 3
    assert solution.hIndex([1, 3, 1]) == 1
    assert solution.hIndex([1, 1]) == 1
    assert solution.hIndex([100]) == 1
