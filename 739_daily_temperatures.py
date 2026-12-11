class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        temps = [0 for _ in range(n)]
        stack = []
        for idx, temp in enumerate(temperatures):
            while len(stack) > 0 and temp > stack[-1][0]:
                _, _idx = stack.pop()
                temps[_idx] = idx - _idx
            stack.append((temp, idx))
        return temps


if __name__ == "__main__":
    solution = Solution()
    assert solution.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1,
        1,
        4,
        2,
        1,
        1,
        0,
        0,
    ]
    assert solution.dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert solution.dailyTemperatures([30, 60, 90]) == [1, 1, 0]
