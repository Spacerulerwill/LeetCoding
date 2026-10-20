class NumArray:
    def __init__(self, nums: list[int]):
        self.prefix_sums = []
        running_total = 0
        for num in nums:
            running_total += num
            self.prefix_sums.append(running_total)

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.prefix_sums[right]
        else:
            return self.prefix_sums[right] - self.prefix_sums[left - 1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)
