class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 0:
            return ""

        min_len = min(len(str) for str in strs)
        longest_common_prefix = []
        for i in range(0, min_len):
            target = strs[0][i]
            if all(str[i] == target for str in strs):
                longest_common_prefix.append(target)
            else:
                break
        return "".join(longest_common_prefix)


if __name__ == "__main__":
    solution = Solution()
    print(solution.longestCommonPrefix(["flower", "flow", "flight"]))
