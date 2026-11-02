from typing import List


class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        set1 = set()
        set2 = set()
        for num in nums:
            if num not in set1:
                set1.add(num)
            elif num not in set2:
                set2.add(num)
            else:
                return False
        return True


if __name__ == "__main__":
    solution = Solution()
    assert solution.isPossibleToSplit([1, 1, 2, 2, 3, 4])
    assert not solution.isPossibleToSplit([1, 1, 1, 1])
    assert solution.isPossibleToSplit([4, 4, 9, 10])
