from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        _min = float("inf")

        def traverse(node: Optional[TreeNode], depth: int = 1):
            if node is None:
                return
            # no point continuing an further if we traverse past the current min depth
            nonlocal _min
            if depth >= _min:
                return
            # is it a leaf?
            if node.left is None and node.right is None:
                _min = min(_min, depth)
                return
            traverse(node.left, depth + 1)
            traverse(node.right, depth + 1)

        traverse(root)
        return _min
