# Definition for a binary tree node.

from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        _min = float('inf')
        last = None
        def traverse(node: Optional[TreeNode]):
            if node is None:
                return
            nonlocal _min, last
            traverse(node.left)
            if last is not None:
                _min = min(_min, abs(node.val - last))
            last = node.val
            traverse(node.right)
        traverse(root)
        return _min