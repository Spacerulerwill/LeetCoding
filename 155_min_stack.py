class MinStack:
    def __init__(self):
        self.min = None
        self.stack = []

    def push(self, value: int) -> None:
        self.stack.append((value, self.min))
        if self.min is None:
            self.min = value
        else:
            self.min = min(self.min, value)

    def pop(self) -> None:
        val, prev_min = self.stack.pop()
        self.min = prev_min

    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.min


if __name__ == "__main__":
    solution = MinStack()
    solution.push(-2)
    solution.push(0)
    solution.push(-3)
    assert solution.getMin() == -3
    solution.pop()
    assert solution.top() == 0
    assert solution.getMin() == -2
