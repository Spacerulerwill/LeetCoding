class Solution:
    def closedIsland(self, grid: list[list[int]]) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])

        # 0 - land
        # 1 - water
        def isClosedIsland(r: int, c: int) -> bool:
            stack = [(r, c)]
            closed = True
            while len(stack) > 0:
                r, c = stack.pop()
                # out of bounds
                if r < 0 or r >= rows or c < 0 or c >= cols:
                    continue
                # we don't care if its water
                if grid[r][c] == 1:
                    continue
                # not a closed island if we have land on any border of the grid
                if (r == 0 or r == rows - 1 or c == 0 or c == cols - 1) and grid[r][
                    c
                ] == 0:
                    closed = False
                # set the land to water
                grid[r][c] = 1
                stack.extend([(r + 1, c), (r, c + 1), (r - 1, c), (r, c - 1)])
            return closed

        for r in range(rows):
            for c in range(cols):
                elem = grid[r][c]
                # if its land, and is a closed island
                if elem == 0 and isClosedIsland(r, c):
                    count += 1
        return count


if __name__ == "__main__":
    solution = Solution()
    assert (
        solution.closedIsland(
            [
                [1, 1, 1, 1, 1, 1, 1, 0],
                [1, 0, 0, 0, 0, 1, 1, 0],
                [1, 0, 1, 0, 1, 1, 1, 0],
                [1, 0, 0, 0, 0, 1, 0, 1],
                [1, 1, 1, 1, 1, 1, 1, 0],
            ]
        )
        == 2
    )
    assert (
        solution.closedIsland([[0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [0, 1, 1, 1, 0]]) == 1
    )
    assert (
        solution.closedIsland(
            [
                [1, 1, 1, 1, 1, 1, 1],
                [1, 0, 0, 0, 0, 0, 1],
                [1, 0, 1, 1, 1, 0, 1],
                [1, 0, 1, 0, 1, 0, 1],
                [1, 0, 1, 1, 1, 0, 1],
                [1, 0, 0, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 1, 1],
            ]
        )
        == 2
    )
    assert (
        solution.closedIsland(
            [
                [0, 0, 1, 1, 0, 1, 0, 0, 1, 0],
                [1, 1, 0, 1, 1, 0, 1, 1, 1, 0],
                [1, 0, 1, 1, 1, 0, 0, 1, 1, 0],
                [0, 1, 1, 0, 0, 0, 0, 1, 0, 1],
                [0, 0, 0, 0, 0, 0, 1, 1, 1, 0],
                [0, 1, 0, 1, 0, 1, 0, 1, 1, 1],
                [1, 0, 1, 0, 1, 1, 0, 0, 0, 1],
                [1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
                [1, 1, 1, 0, 0, 1, 0, 1, 0, 1],
                [1, 1, 1, 0, 1, 1, 0, 1, 1, 0],
            ]
        )
        == 5
    )
