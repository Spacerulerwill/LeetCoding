class Solution:
    def climbStairs(self, n: int) -> int:
        # it is just n+1th fibonnaci number
        n += 1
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
    
    def dpClimbStairs(self, n: int) -> int:
            if n < 2:
                 return 1
            
            dp = [0 for _ in range(n+1)]
            dp[-1] = 1
            dp[-2] = 1
            for i in range(n-2, -1, -1):
                 dp[i] = dp[i+1] + dp[i+2]
            return dp[0]
    
    
    def recursiveClimbStairs(self, n: int) -> int:
        result = 0
        def inner(step: int):
            if step == n:
                nonlocal result
                result += 1
                return

            inner(step + 1)
            if step <= n - 2:
                inner(step + 2)

        inner(0)
        return result

if __name__ == "__main__":
    solution = Solution()
    assert solution.climbStairs(2) == 2
    assert solution.climbStairs(3) == 3