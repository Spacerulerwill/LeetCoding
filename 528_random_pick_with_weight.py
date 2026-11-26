import random


class Solution:
    def __init__(self, w: list[int]):
        # build prefix sums
        self.prefix = []
        running_sum = 0
        for num in w:
            self.prefix.append(running_sum)
            running_sum += num
        self.max = running_sum

    def pickIndex(self) -> int:
        # pick a number from one to max - 1
        rand = random.randint(0, self.max - 1)
        i = 0
        j = len(self.prefix) - 1
        while i <= j:
            mid = (i + j) // 2
            mid_next = mid + 1
            if rand >= self.prefix[mid] and (
                mid_next >= len(self.prefix) or rand < self.prefix[mid_next]
            ):
                return mid
            elif self.prefix[mid] < rand:
                i = mid + 1
            else:
                j = mid - 1


if __name__ == "__main__":
    solution = Solution([1])
    print(solution.pickIndex())
