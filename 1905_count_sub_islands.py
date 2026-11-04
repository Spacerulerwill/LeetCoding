class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        # 1 - land
        # 0 - water

        rows = len(grid1)
        cols = len(grid1[0])

        grid1_island_cells = set()

        # increment counter for island in grid 1
        def get_island(row: int, col: int):
            nonlocal grid1_island_cells
            stack = [(row, col)]
            while len(stack) > 0:
                r, c = stack.pop()
                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                if grid1[r][c] == 1:
                    grid1[r][c] = 0
                    grid1_island_cells.add((r, c))
                    stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])

        # count every cell thats in an island in grid 1
        for r, row in enumerate(grid1):
            for c, col in enumerate(row):
                if col == 1:
                    get_island(r, c)

        # for each island in grid 2, decrement the counter for each cell
        # if we come across an island cell for grid 2 that:
        # * isn't in the counter yet
        # * or the count is zero
        # it is not a sub island

        def is_subisland(row: int, col: int) -> bool:
            subisland = True
            stack = [(row, col)]
            while len(stack) > 0:
                r, c = stack.pop()
                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                if grid2[r][c] == 1:
                    grid2[r][c] = 0
                    if (r, c) not in grid1_island_cells:
                        subisland = False
                    stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])
            return subisland

        subislands = 0
        for r, row in enumerate(grid2):
            for c, col in enumerate(row):
                if col == 1:
                    if is_subisland(r, c):
                        subislands += 1

        return subislands


if __name__ == "__main__":
    solution = Solution()
    assert (
        solution.countSubIslands(
            [
                [1, 1, 1, 0, 0],
                [0, 1, 1, 1, 1],
                [0, 0, 0, 0, 0],
                [1, 0, 0, 0, 0],
                [1, 1, 0, 1, 1],
            ],
            [
                [1, 1, 1, 0, 0],
                [0, 0, 1, 1, 1],
                [0, 1, 0, 0, 0],
                [1, 0, 1, 1, 0],
                [0, 1, 0, 1, 0],
            ],
        )
        == 3
    )
