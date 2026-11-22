class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for token in tokens:
            try:
                val = int(token)
                stack.append(val)
            except ValueError:
                if token == "+":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(a + b)
                elif token == "*":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(a * b)
                elif token == "-":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(a - b)
                elif token == "/":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(int(a / b))
        return stack[0]


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.evalRPN(
            ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
        )
    )
    # assert solution.evalRPN(["2","1","+","3","*"]) == 9
