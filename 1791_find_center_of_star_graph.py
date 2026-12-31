class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        candidate_1 = edges[0][0]
        candidate_2 = edges[0][1]

        if candidate_1 in edges[1]:
            return candidate_1
        else:
            return candidate_2


if __name__ == "__main__":
    solution = Solution()
    assert solution.findCenter([[1, 2], [2, 3], [4, 2]]) == 2
    assert solution.findCenter([[1, 2], [5, 1], [1, 3], [1, 4]]) == 1
