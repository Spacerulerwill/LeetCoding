class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1:
            return 1
        a = 0
        b = 1
        for _ in range(n-2):
            next = a + b
            a = b
            b = next
        return a + b
            

if __name__ == "__main__":
    solution = Solution()
    assert solution.fib(2) == 1
    assert solution.fib(3) == 2
    assert solution.fib(4) == 3