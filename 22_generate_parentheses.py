class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        result = []

        def inner(open: int, current: list[str]):
            nonlocal result
            if len(current) == n * 2:
                result.append("".join(current))
                return
            # the case where add a (
            if not (len(current) + open + 2 > n * 2):
                inner(open + 1, current + ["("])
            # the case where add a )
            if open > 0:
                inner(open - 1, current + [")"])

        inner(0, [])
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.generateParenthesis(3) == [
        "((()))",
        "(()())",
        "(())()",
        "()(())",
        "()()()",
    ]
    assert solution.generateParenthesis(1) == ["()"]
