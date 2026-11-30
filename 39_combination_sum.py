class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        result = []

        def backtrack(i: int, current: list[int], sum: int):
            nonlocal result
            # as per the description
            if len(current) >= 150:
                return
            if i == n:
                return
            # found the sum!
            if sum == target:
                result.append(current)
                return
            # stop backtracking, the constraints only allow positive numbers
            if sum > target:
                return
            # we made it to the end without reaching the sum
            # we add the current num, do not advance
            backtrack(i, current + [candidates[i]], sum + candidates[i])
            # we do not add the current num, advance
            backtrack(i + 1, current, sum)

        backtrack(0, [], 0)
        return result


if __name__ == "__main__":
    solution = Solution()
    assert solution.combinationSum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert solution.combinationSum([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    assert solution.combinationSum([2], 1) == []
