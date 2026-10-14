class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            "(": ")",
            "[": "]",
            "{": "}"
        }
        stack = []
        for char in s:
            if char in mapping:
                stack.append(char)
            else:
                if len(stack) > 0:
                    top = stack.pop()
                    if mapping[top] != char:
                        return False
                else:
                    return False
        return len(stack) == 0

if __name__ == "__main__":
    solution = Solution()
    assert solution.isValid("()")
    assert solution.isValid(r"()[]{}")
    assert not solution.isValid("(]")
    assert solution.isValid("([])")
    assert not solution.isValid("([)]")
    assert not solution.isValid("[")