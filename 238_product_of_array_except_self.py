class Solution:
    # this solution uses O(1) memory as the output array does not count towards memory complexty
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0 for _ in range(n)]
        result[0] = 1
        running_product = 1
        for i in range(1, n):
            running_product *= nums[i - 1]
            result[i] = running_product

        running_product = 1
        for i in range(n - 2, -2, -1):
            if i == n - 2:
                running_product = 1
            else:
                running_product *= nums[i + 2]
            result[i + 1] *= running_product
        return result

    def linearMemoryProductExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        prefix_product = [0 for _ in range(n)]
        prefix_product[0] = 1
        running_product = 1
        for i in range(1, n):
            running_product *= nums[i - 1]
            prefix_product[i] = running_product

        suffix_product = [0 for _ in range(n)]
        suffix_product[-1] = 1
        running_product = 1
        for i in range(n - 2, -1, -1):
            running_product *= nums[i + 1]
            suffix_product[i] = running_product

        return [i * j for i, j in zip(prefix_product, suffix_product)]


if __name__ == "__main__":
    solution = Solution()
    assert solution.linearMemoryProductExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert solution.linearMemoryProductExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    assert solution.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
