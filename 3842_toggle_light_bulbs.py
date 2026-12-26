class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        states = [False] * 100
        for bulb in bulbs:
            bulb -= 1
            states[bulb] = not states[bulb]
        return [i + 1 for i in range(100) if states[i]]


if __name__ == "__main__":
    solution = Solution()
    assert solution.toggleLightBulbs([10, 30, 20, 10]) == [20, 30]
    assert solution.toggleLightBulbs([100, 100]) == []
