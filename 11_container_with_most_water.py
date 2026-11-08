class Solution:
    def maxArea(self, height: list[int]) -> int:
        low = 0
        high = len(height) - 1
        _max = 0
        while low < high:
            shortest = min(height[low], height[high])
            area = (high - low) * shortest
            _max = max(_max, area)
            if height[low] == height[high]:
                low += 1
                high -= 1
            elif height[low] > height[high]:
                high -= 1
            else:
                low += 1
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert solution.maxArea([1, 1]) == 1
