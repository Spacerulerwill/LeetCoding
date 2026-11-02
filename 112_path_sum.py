# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        stack = [(root, 0)]
        while len(stack) > 0:
            node, pathSum = stack.pop()
            if not node:
                continue
            newSum = pathSum + node.val
            if newSum == targetSum and node.left is None and node.right is None:
                return True
            stack.extend([(node.left, newSum), (node.right, newSum)])
        return False
