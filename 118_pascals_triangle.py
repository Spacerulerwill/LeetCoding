class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        if numRows == 1:
            return [[1]]
        elif numRows == 2:
            return [[1], [1, 1]]
        else:
            rows = [[1], [1, 1]]
            for i in range(2, numRows):
                prevRow = rows[-1]
                row = [1]
                for j in range(len(prevRow) - 1):
                    row.append(prevRow[j] + prevRow[j + 1])
                row.append(1)
                rows.append(row)
            return rows


if __name__ == "__main__":
    solution = Solution()
    assert solution.generate(5) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
        [1, 4, 6, 4, 1],
    ]
    assert solution.generate(1) == [[1]]
