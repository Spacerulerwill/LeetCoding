class Solution:
    def trap(self, height: list[int]) -> int:
        trapped = 0

        # find peak
        max_index = 0
        max = 0
        for idx, num in enumerate(height):
            if num > max:
                max = num
                max_index = idx

        # find first non zero index
        first = 0
        for idx, num in enumerate(height):
            if num != 0:
                first = idx
                break

        # up to the peak from the left
        current_max = height[first]
        stack = []
        for i in range(first, max_index + 1):
            if height[i] >= current_max:
                height_from_this_pool = 0
                while len(stack) > 0:
                    num = stack.pop()
                    height_from_this_pool += current_max - num
                current_max = height[i]
                trapped += height_from_this_pool
            else:
                stack.append(height[i])

        # find last non zero index
        last = 0
        for idx, num in reversed(list(enumerate(height))):
            if num != 0:
                last = idx
                break

        # up to the peak from the right
        current_max = height[last]
        stack = []
        for i in range(last, max_index - 1, -1):
            if height[i] >= current_max:
                height_from_this_pool = 0
                while len(stack) > 0:
                    num = stack.pop()
                    height_from_this_pool += current_max - num
                current_max = height[i]
                trapped += height_from_this_pool
            else:
                stack.append(height[i])

        return trapped


if __name__ == "__main__":
    solution = Solution()
    print(solution.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
    print(solution.trap([4, 2, 0, 3, 2, 5]))
