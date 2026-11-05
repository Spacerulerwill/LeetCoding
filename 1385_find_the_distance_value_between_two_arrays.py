class BruteForceSolution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        count = 0
        for num1 in arr1:
            for num2 in arr2:
                if abs(num1 - num2) <= d:
                    break
            else:
                count += 1
        return count


class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        # use binary search to determine if arr2 has a number with a distance <= d to our target
        def search(target: int) -> bool:
            low = 0
            high = len(arr2) - 1
            while low <= high:
                mid = (low + high) // 2
                middle_num = arr2[mid]
                if abs(middle_num - target) <= d:
                    return True
                elif middle_num > target:
                    high = mid - 1
                else:
                    low = mid + 1
            return False

        count = 0
        arr2.sort()
        print(arr2)
        for num in arr1:
            # binary search for an element with distance of less than equal to d
            # if one is found, do not count it
            if not search(num):
                count += 1
        return count


if __name__ == "__main__":
    solution = BruteForceSolution()
    assert solution.findTheDistanceValue([4, 5, 8], [10, 9, 1, 8], 2) == 2
    assert solution.findTheDistanceValue([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3) == 2
    assert solution.findTheDistanceValue([2, 1, 100, 3], [-5, -2, 10, -3, 7], 6) == 1

    solution = Solution()
    assert (
        solution.findTheDistanceValue([-3, 10, 2, 8, 0, 10], [-9, -1, -4, -9, -8], 9)
        == 2
    )
