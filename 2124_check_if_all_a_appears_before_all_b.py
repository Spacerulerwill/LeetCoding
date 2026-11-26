class Solution:
    def checkString(self, s: str) -> bool:
        seen_b = False
        for char in s:
            if char == "a" and seen_b:
                return False
            elif char == "b":
                seen_b = True
        return True


if __name__ == "__main__":
    solution = Solution()
    assert solution.checkString("aaabbb") == True
    assert solution.checkString("abab") == False
    assert solution.checkString("bbb") == True
