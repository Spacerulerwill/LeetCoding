import heapq
import math
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int

    def length(self) -> float:
        return math.sqrt(self.x * self.x + self.y * self.y)

    def __lt__(self, other: Point) -> bool:
        return self.length() < other.length()


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        if k == len(points):
            return points
        points = [Point(x, y) for x, y in points]
        heapq.heapify(points)
        result = []
        for _ in range(k):
            val = heapq.heappop(points)
            result.append(val)
        return [[point.x, point.y] for point in result]


if __name__ == "__main__":
    solution = Solution()
    assert solution.kClosest([[1, 3], [-2, 2]], 1) == [[-2, 2]]
    assert solution.kClosest([[3, 3], [5, -1], [-2, 4]], 2) == [[3, 3], [-2, 4]]
    assert solution.kClosest([[0, 1], [1, 0]], 2) == [[0, 1], [1, 0]]
    assert solution.kClosest([[1, 3], [-2, 2], [2, -2]], 2) == [[2, -2], [-2, 2]]
