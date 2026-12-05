class Solution:
    def resultingString(self, s: str) -> str:
        def create_adjancet_map() -> dict[str, set[str]]:
            adjacent_map = {}
            for i in range(26):
                cur = chr(97 + i)
                next = chr(97 + ((i + 1) % 26))
                prev = chr(97 + ((i - 1) % 26))
                adjacent_map[cur] = {next, prev}
            return adjacent_map

        adjacent_map = create_adjancet_map()

        stack = []
        i = 0
        n = len(s)
        while i < n:
            cur = s[i]
            if len(stack) == 0:
                stack.append(cur)
                i += 1
                continue
            last = stack[-1]
            if last in adjacent_map[cur]:
                stack.pop()
            else:
                stack.append(cur)
            i += 1
        return "".join(stack)

        # def remove_adjacents(input: str) -> tuple[str, int]:
        #    stack = []
        #    n = len(input)
        #    i = 0
        #    ops = 0
        #    while i < n:
        #        cur = input[i]
        #        if i == n - 1:
        #            stack.append(cur)
        #            i += 1
        #            continue


#
#        next = input[i+1]
#        if next in adjacent_map[cur]:
#            i += 2
#            ops += 1
#            continue
#
#        stack.append(cur)
#        i += 1
#    return "".join(stack), ops
#
# while True:
#    s, ops= remove_adjacents(s)
#    print(s, ops)
#    if len(s) < 2 or ops == 0:
#        return s

if __name__ == "__main__":
    solution = Solution()
    print(solution.resultingString("abc"))
    print(solution.resultingString("llgjfilkhgiil"))
