class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        # 1 - land
        # 0 - water

        rows = len(grid)
        cols = len(grid[0])

        def fill_island(row: int, col: int):
            stack = [(row, col)]
            while len(stack) > 0:
                r, c = stack.pop()
                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                if grid[r][c] == "1":
                    grid[r][c] = 0
                    stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])

        count = 0

        for r, row in enumerate(grid):
            for c, col in enumerate(row):
                if col == "1":
                    fill_island(r, c)
                    count += 1
        return count


if __name__ == "__main__":
    solution = Solution()
    assert (
        solution.numIslands(
            [
                ["1", "1", "1", "1", "0"],
                ["1", "1", "0", "1", "0"],
                ["1", "1", "0", "0", "0"],
                ["0", "0", "0", "0", "0"],
            ]
        )
        == 1
    )

    assert (
        solution.numIslands(
            [
                ["1", "1", "0", "0", "0"],
                ["1", "1", "0", "0", "0"],
                ["0", "0", "1", "0", "0"],
                ["0", "0", "0", "1", "1"],
            ]
        )
        == 3
    )
