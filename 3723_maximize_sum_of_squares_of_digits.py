class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        # impossible case
        # if we have num digits, the sum of the digits cannot be greater than 9 * num
        if sum > num * 9:
            return ""

        nines = sum // 9
        remainder = sum % 9

        if remainder == 0:
            return "9" * nines + "0" * (num - nines)
        else:
            result = "9" * nines
            if remainder != 0:
                result += str(remainder)
            result += "0" * (num - nines - 1)
            return result
    

if __name__ == "__main__":
    solution = Solution()
    assert solution.maxSumOfSquares(1, 10) == ""  
    assert solution.maxSumOfSquares(2, 3) == "30" 
    assert solution.maxSumOfSquares(2, 17) == "98"
    assert solution.maxSumOfSquares(1, 9) == "9"
    assert solution.maxSumOfSquares(2, 9) == "90"
    assert solution.maxSumOfSquares(3, 10) == "910"

  