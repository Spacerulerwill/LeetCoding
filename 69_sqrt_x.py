class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0
        if x == 1:
            return 1

        low = 0
        high = x

        while low < high:
            mid = (low + high) // 2
            squared = mid * mid

            # we found it if squared
            if squared == x:
                return mid
            # we found it if its bigger than x, but (mid-1) ^ 2 is smaller
            if squared > x and (mid - 1) ** 2 < x:
                return mid - 1
            # we found if it its smaller, but (mid+1) ^ 2 is bigger
            if squared < x and (mid + 1) ** 2 > x:
                return mid

            elif squared > x:
                high = mid - 1
            else:
                low = mid + 1
        return high


if __name__ == "__main__":
    solution = Solution()
    assert solution.mySqrt(4) == 2
    assert solution.mySqrt(8) == 2
    assert solution.mySqrt(0) == 0
    assert solution.mySqrt(1) == 1
    assert solution.mySqrt(3) == 1
    assert solution.mySqrt(9) == 3
