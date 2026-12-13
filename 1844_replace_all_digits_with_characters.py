from itertools import batched


class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(ch: str, n: int) -> str:
            return chr(ord(ch) + n)

        result = []
        for tuple in batched(s, 2):
            if len(tuple) != 2:
                result.append(tuple[0])
                break
            ch, n = tuple
            result.append(ch)
            result.append(shift(ch, int(n)))
        return "".join(result)


if __name__ == "__main__":
    solution = Solution()
    assert solution.replaceDigits("a1c1e1") == "abcdef"
    assert solution.replaceDigits("a1b2c3d4e") == "abbdcfdhe"
