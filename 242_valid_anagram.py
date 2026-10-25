from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter = Counter()
        for char in s:
            counter[char] += 1
        for char in t:
            counter[char] -= 1
        return all(count == 0 for count in counter.values())


if __name__ == "__main__":
    solution = Solution()
    assert solution.isAnagram("anagram", "nagaram")
    assert not solution.isAnagram("car", "rat")
