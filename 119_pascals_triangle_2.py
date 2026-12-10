from math import comb


class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        rowIndex += 1
        row = []
        for i in range(rowIndex):
            row.append(comb(rowIndex - 1, i))
        return row


if __name__ == "__main__":
    solution = Solution()
    assert solution.getRow(3) == [1, 3, 3, 1]
    assert solution.getRow(0) == [1]
    assert solution.getRow(1) == [1, 1]
