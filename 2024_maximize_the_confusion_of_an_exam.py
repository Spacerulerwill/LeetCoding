# if trying to maximise the amount of 'T's in a row, we must find the longest substing with at most k 'F's and vice versa
# this requires two passes, one to find most 'T's in a row and one to find most 'F's
class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        n = len(answerKey)

        def helper(target: str):
            _max = 0
            count = 0
            i = 0
            j = 0
            while j < n:
                answer = answerKey[j]
                if answer == target:
                    if count < k:
                        count += 1
                        j += 1
                    else:
                        if answerKey[i] == target:
                            count -= 1
                        i += 1
                else:
                    j += 1
                _max = max(_max, j - i)
            return _max

        return max(helper("T"), helper("F"))


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxConsecutiveAnswers("FFFTTFTTFT", 3))
