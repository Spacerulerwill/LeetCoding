class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"

        less_than_20 = [
            "One",
            "Two",
            "Three",
            "Four",
            "Five",
            "Six",
            "Seven",
            "Eight",
            "Nine",
            "Ten",
            "Eleven",
            "Twelve",
            "Thirteen",
            "Fourteen",
            "Fifteen",
            "Sixteen",
            "Seventeen",
            "Eighteen",
            "Nineteen",
        ]
        tens = [
            "Ten",
            "Twenty",
            "Thirty",
            "Forty",
            "Fifty",
            "Sixty",
            "Seventy",
            "Eighty",
            "Ninety",
        ]
        suffixes = ["Thousand", "Million", "Billion"]

        def convert_section(section: int) -> list[str]:
            def convert_double_digit(section: int) -> list[str]:
                tens_place_val = section // 10
                if tens_place_val < 2:
                    return [less_than_20[section - 1]]

                tens_val = tens[tens_place_val - 1]
                if section % 10 == 0:
                    return [tens_val]
                else:
                    ones_val = less_than_20[(section % 10) - 1]
                    return [ones_val, tens_val]

            if section < 100:
                return convert_double_digit(section)

            if section < 1000:
                hundreds_place_value = section // 100
                hundreds_val = less_than_20[hundreds_place_value - 1]
                if section % 100 == 0:
                    return ["Hundred", hundreds_val]
                else:
                    result = convert_double_digit(section % 100)
                    result.extend(["Hundred", hundreds_val])
                    return result

            raise ValueError("Section >= 1000")

        result = []
        i = 0
        while num > 0:
            section = num % 1000
            if section != 0:
                converted_section = convert_section(section)
                if i > 0:
                    result.append(suffixes[i - 1])
                result.extend(converted_section)
            num //= 1000
            i += 1
        return " ".join(reversed(result))


if __name__ == "__main__":
    solution = Solution()
    assert solution.numberToWords(123) == "One Hundred Twenty Three"
    assert solution.numberToWords(12345) == "Twelve Thousand Three Hundred Forty Five"
    assert (
        solution.numberToWords(1234567)
        == "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
    )
    assert solution.numberToWords(101) == "One Hundred One"
    assert solution.numberToWords(1000) == "One Thousand"
    assert solution.numberToWords(0) == "Zero"
