class Solution:
    def countIslands(self, grid: list[list[int]], k: int) -> int:
        count = 0
        rows = len(grid)
        cols = len(grid[0])

        # 0 - land
        # 1 - water
        def isIslandDivisibleByK(r: int, c: int) -> bool:
            stack = [(r, c)]
            closed = True
            total = 0
            while len(stack) > 0:
                r, c = stack.pop()
                # out of bounds, or water
                if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
                    continue
                total += grid[r][c]
                grid[r][c] = 0
                stack.extend([(r + 1, c), (r, c + 1), (r - 1, c), (r, c - 1)])
            return total % k == 0

        for r in range(rows):
            for c in range(cols):
                elem = grid[r][c]
                # if its land, and is a closed island
                if elem != 0 and isIslandDivisibleByK(r, c):
                    count += 1
        return count


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.countIslands(
            [
                [0, 2, 1, 0, 0],
                [0, 5, 0, 0, 5],
                [0, 0, 1, 0, 0],
                [0, 1, 4, 7, 0],
                [0, 2, 0, 0, 8],
            ],
            5,
        )
    )
