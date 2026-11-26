class Solution:
    def romanToInt(self, s: str) -> int:
        numeral_map = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

        if len(s) == 1:
            return numeral_map[s]

        total = 0
        n = len(s)
        for i in range(n):
            cur = numeral_map[s[i]]

            # last one - no next
            if i == n - 1:
                total += cur
                continue

            # if next is bigger than current, we subtract cur
            next = numeral_map[s[i + 1]]
            if next > cur:
                total -= cur
            else:
                total += cur
        return total


if __name__ == "__main__":
    solution = Solution()
    assert solution.romanToInt("III") == 3
    assert solution.romanToInt("LVIII") == 58
    assert solution.romanToInt("MCMXCIV") == 1994
