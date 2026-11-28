class Solution:
    def reverse(self, x: int) -> int:
        max = (2**31) - 1
        min = -(2**31)
        negative = x < 0
        x = abs(x)
        new = 0
        while x > 0:
            digit = x % 10
            # overflow check
            if negative:
                if new > ((min * -1) - digit) // 10:
                    return 0
            else:
                if new > (max - digit) // 10:
                    return 0
            new = 10 * new + digit
            x //= 10
        if negative:
            new *= -1
        return new


# overflow occurs if
# new * 10 + digit > max
# new > (max - digit) // 10

if __name__ == "__main__":
    solution = Solution()
    print(solution.reverse(-123))
