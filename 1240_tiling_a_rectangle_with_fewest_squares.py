class Solution:
    def tilingRectangle(self, n: int, m: int) -> int:
        grid = [[0 for _ in range(m)] for _ in range(n)]
        min_squares = float("inf")
        max_square_size = min(n, m)
        _max = max(n, m)

        def backtrack(r: int = 0, c: int = 0, squares: int = 0):
            nonlocal min_squares
            # cannot place more than this
            if squares > _max:
                return
            # no point in continuing if worse than our current minimum
            if squares > min_squares:
                return
            # expand square as far as we can, frm max_square_size to 1
            for square_size in range(max_square_size, 0, -1):
                # is there enough room to fill a square in here?
                if square_size > n - r or square_size > m - c:
                    continue
                # is this area already empty? (avoid overlapping squares)
                empty = True
                for dr in range(square_size):
                    for dc in range(square_size):
                        if grid[r + dr][c + dc] == 1:
                            empty = False
                            break
                    if not empty:
                        break
                if not empty:
                    continue
                # fill in the square
                for dr in range(square_size):
                    for dc in range(square_size):
                        grid[r + dr][c + dc] = 1
                squares += 1
                # advance to the next empty spcae
                new_r = r
                new_c = c
                at_end = False
                while True:
                    # we have reached the end of the grid from our advancing
                    # we set a flag and break out of the loop
                    if new_r == n:
                        at_end = True
                        break
                    if grid[new_r][new_c] == 0:
                        backtrack(new_r, new_c, squares)
                        break
                    new_c += 1
                    if new_c == m:
                        new_r += 1
                        new_c = 0
                # reset after backtracking
                for dr in range(square_size):
                    for dc in range(square_size):
                        grid[r + dr][c + dc] = 0
                # have we got a new minimum
                if at_end:
                    min_squares = min(min_squares, squares)
                    return
                squares -= 1

        backtrack()
        return min_squares


if __name__ == "__main__":
    solution = Solution()
    print(solution.tilingRectangle(2, 3))
    print(solution.tilingRectangle(11, 13))
