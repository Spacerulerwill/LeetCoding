# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        _max = 0
        stack = [(root, 1)]
        while len(stack) > 0:
            cur, depth = stack.pop()
            if not cur:
                continue
            _max = max(_max, depth)
            stack.extend([(cur.left, depth + 1), (cur.right, depth + 1)])
        return _max
