from itertools import batched


class Solution:
    def digitSum(self, s: str, k: int) -> str:
        working = list(s)
        while sum(len(chunk) for chunk in working) > k:
            new = []
            groups = list(batched(working, k))
            for group in groups:
                summed = str(sum(int(digit) for digit in group))
                new.extend(list(summed))
            working = new
            print(new)
        return "".join(working)


if __name__ == "__main__":
    solution = Solution()
    assert solution.digitSum("11111222223", 3) == "135"
    assert solution.digitSum("00000000", 3) == "000"
    assert solution.digitSum("01234567890", 2) == "27"
