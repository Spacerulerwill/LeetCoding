# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []

        if root.left is not None:
            left = self.inorderTraversal(root.left)
        else:
            left = []

        if root.right is not None:
            right = self.inorderTraversal(root.right) 
        else:
            right = [] 

        return left + [root.val] + right
