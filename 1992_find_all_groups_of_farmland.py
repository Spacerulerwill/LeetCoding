class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        result = []
        rows = len(land)
        cols = len(land[0])

        def mark_off_land(r: int, c: int):
            nonlocal result
            height = 0
            while r + height < rows and land[r + height][c] == 1:
                height += 1

            width = 0
            while c + width < cols and land[r][c + width] == 1:
                width += 1

            start_r = r
            start_c = c
            for r in range(start_r, start_r + height):
                for c in range(start_c, start_c + width):
                    land[r][c] = 0
            result.append([start_r, start_c, start_r + height - 1, start_c + width - 1])

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    mark_off_land(r, c)

        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [
        [0, 0, 0, 0],
        [1, 1, 2, 2],
    ]
    assert solution.findFarmland([[1, 1], [1, 1]]) == [[0, 0, 1, 1]]
    assert solution.findFarmland([[0]]) == []
