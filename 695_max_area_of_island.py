class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        # 1 - land
        # 0 - water

        rows = len(grid)
        cols = len(grid[0])

        def fill_island(row: int, col: int):
            nonlocal _max
            stack = [(row, col)]
            size = 0
            while len(stack) > 0:
                r, c = stack.pop()
                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                if grid[r][c] == 1:
                    grid[r][c] = 0
                    size += 1
                    stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])
            _max = max(_max, size)

        _max = 0

        for r, row in enumerate(grid):
            for c, col in enumerate(row):
                if col == 1:
                    fill_island(r, c)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert (
        solution.maxAreaOfIsland(
            [
                [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
                [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0],
                [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
            ]
        )
        == 6
    )

    assert solution.maxAreaOfIsland([[0, 0, 0, 0, 0, 0, 0, 0]]) == 0
