class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if len(prices) < 2:
            return 0
        
        n = len(prices)
        # calculate minimum before each index (including itself)
        min_before = [0 for _ in range(n)]
        _min = prices[0]
        for i in range(n):
            _min  = min(_min, prices[i])
            min_before[i] = _min

        max_after = [0 for _ in range(n)]
        max_after[-1] = -1
        _max = prices[-1]
        for i in range(n-2, -1, -1):
            _max = max(_max, prices[i+1])
            max_after[i] = _max

        result = 0
        for _min, _max in zip(min_before, max_after):
            result = max(_max - _min, result)
        return result

        

if __name__ == "__main__":
    solution = Solution()
    assert solution.maxProfit([7,1,5,3,6,4]) == 5
    assert solution.maxProfit([7,6,4,3,1]) == 0