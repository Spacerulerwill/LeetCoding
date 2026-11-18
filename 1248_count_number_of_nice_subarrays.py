from collections import Counter


class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        prefix = [0]
        odds = 0
        for num in nums:
            if num % 2 == 1:
                odds += 1
            prefix.append(odds)

        result = 0
        seen = Counter()
        for num in prefix:
            if num >= k:
                compliment = num - k
                result += seen[compliment]
            seen[num] += 1
        return result


if __name__ == "__main__":
    solution = Solution()
    solution.numberOfSubarrays([1, 1, 2, 1, 1], 3)
