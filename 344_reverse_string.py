class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        low = 0
        high = len(s) - 1
        while low < high:
            s[low], s[high] = s[high], s[low]
            low += 1
            high -= 1


def check(input: str):
    solution = Solution()
    s = list(input)
    solution.reverseString(s)
    assert input[::-1] == "".join(s)


if __name__ == "__main__":
    check("hello")
    check("hannah")
