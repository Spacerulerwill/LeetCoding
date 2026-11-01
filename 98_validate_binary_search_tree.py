from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        previous = None
        def inorder(node: Optional[TreeNode]) -> bool:
            nonlocal previous
            if not node:
                return True
            if not inorder(node.left):
                return False
            if previous is not None and node.val <= previous:
                return False
            previous = node.val
            return inorder(node.right)
        return inorder(root)