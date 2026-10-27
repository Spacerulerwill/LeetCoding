# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from typing import Optional


class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        def inner(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
            if left is None and right is None:
                return True
            if left is None or right is None:
                return False

            return (
                left.val == right.val
                and inner(left.left, right.right)
                and inner(left.right, right.left)
            )

        return inner(root.left, root.right)
