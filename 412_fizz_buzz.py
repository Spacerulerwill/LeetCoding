class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        answer = []
        for i in range(n):
            i += 1
            is_mod_3 = i % 3 == 0
            is_mod_5 = i % 5 == 0
            if is_mod_3 and is_mod_5:
                answer.append("FizzBuzz")
            elif is_mod_3:
                answer.append("Fizz")
            elif is_mod_5:
                answer.append("Buzz")
            else:
                answer.append(str(i))
        return answer


if __name__ == "__main__":
    solution = Solution()
    assert solution.fizzBuzz(3) == ["1", "2", "Fizz"]
    assert solution.fizzBuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert solution.fizzBuzz(15) == [
        "1",
        "2",
        "Fizz",
        "4",
        "Buzz",
        "Fizz",
        "7",
        "8",
        "Fizz",
        "Buzz",
        "11",
        "Fizz",
        "13",
        "14",
        "FizzBuzz",
    ]
