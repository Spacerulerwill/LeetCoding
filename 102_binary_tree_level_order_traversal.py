from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        result = []
        q = deque([root])
        while (n := len(q)) > 0:
            row = []
            for _ in range(n):
                current = q.popleft()
                if current is None:
                    continue
                row.append(current.val)
                q.extend([current.left, current.right])
            if len(result) > 0:
                result.append(row)
        return result
