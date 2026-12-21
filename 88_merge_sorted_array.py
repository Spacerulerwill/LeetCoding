class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m - 1
        j = n - 1
        k = m + n - 1
        while k >= 0:
            if i == -1:
                nums1[k] = nums2[j]
                j -= 1
                k -= 1
                continue

            if j == -1:
                nums1[k] = nums1[i]
                i -= 1
                k -= 1
                continue

            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                k -= 1
                i -= 1
            elif nums2[j] > nums1[i]:
                nums1[k] = nums2[j]
                k -= 1
                j -= 1
            else:
                nums1[k] = nums1[i]
                k -= 1
                i -= 1


def check(nums1: list[int], m: int, nums2: list[int], n: int, expected: list[int]):
    solution = Solution()
    solution.merge(nums1, m, nums2, n)
    assert nums1 == expected


if __name__ == "__main__":
    solution = Solution()
    check([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3, [1, 2, 2, 3, 5, 6])
    check([1], 1, [], 0, [1])
    check([0], 0, [1], 1, [1])
