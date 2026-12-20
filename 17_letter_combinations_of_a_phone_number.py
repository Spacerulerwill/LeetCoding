class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        results = []
        letter_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        def backtrack(i: int, current: list[str]):
            nonlocal results
            if i == len(digits):
                results.append("".join(current))
                return
            num = digits[i]
            letters = letter_map[num]
            for letter in letters:
                backtrack(i + 1, current + [letter])

        backtrack(0, [])
        return results


if __name__ == "__main__":
    solution = Solution()
    assert solution.letterCombinations("23") == [
        "ad",
        "ae",
        "af",
        "bd",
        "be",
        "bf",
        "cd",
        "ce",
        "cf",
    ]
    assert solution.letterCombinations("2") == ["a", "b", "c"]
