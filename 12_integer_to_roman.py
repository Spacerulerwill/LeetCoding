class Solution:
    def intToRoman(self, num: int) -> str:
        # I - 1
        # V - 5
        # X - 10
        # L - 50
        # C - 100
        # D - 500
        # M - 1000

        map = [
            # digits
            ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"],
            # tens
            ["X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"],
            # hundreds
            ["C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"],
            # thousands
            ["M", "MM", "MMM"],
        ]

        result = []
        i = 0
        while num > 0:
            digit = num % 10
            if digit > 0:
                result.append(map[i][digit - 1])
            num //= 10
            i += 1
        return "".join(reversed(result))


if __name__ == "__main__":
    solution = Solution()
    assert solution.intToRoman(3749) == "MMMDCCXLIX"
    assert solution.intToRoman(58) == "LVIII"
    assert solution.intToRoman(1994) == "MCMXCIV"
