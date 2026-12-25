class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n == 1:
            return
        k %= n

        def reverse(arr: list[int], i: int, j: int):
            while i < j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1

        reverse(nums, 0, n - 1)
        reverse(nums, 0, k - 1)
        reverse(nums, k, n - 1)


def check(nums: list[int], k: int, result: list[int]) -> None:
    solution = Solution()
    solution.rotate(nums, k)
    assert nums == result


if __name__ == "__main__":
    solution = Solution()
    check([1, 2, 3, 4, 5], 3, [3, 4, 5, 1, 2])
    check([1], 100000, [1])
    check([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4])
    check([-1, -100, 3, 99], 2, [3, 99, -1, -100])
