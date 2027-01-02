class Solution:
    def secondHighest(self, s: str) -> int:
        _max = None
        second_max = None
        for char in s:
            if char.isnumeric():
                val = int(char)
                if _max is None:
                    _max = val
                elif val > _max:
                    second_max = _max
                    _max = val
                elif val != _max and (second_max is None or val > second_max):
                    second_max = val

        return -1 if second_max is None else second_max


if __name__ == "__main__":
    solution = Solution()
    assert solution.secondHighest("dfa12321afd") == 2
    assert solution.secondHighest("abc1111") == -1
    assert solution.secondHighest("sjhtz8344") == 4
    assert solution.secondHighest("ck077") == 0
