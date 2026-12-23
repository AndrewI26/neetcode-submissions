# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def height(node: TreeNode):
    return max(1 + (height(node.left) if node.left else 0), 1 + (height(node.right) if node.right else 0))

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        h_l = height(root.left) if root.left else 0
        h_r = height(root.right) if root.right else 0

        return abs(h_l - h_r) <= 1 and (self.isBalanced(root.left) if root.left else True) and (self.isBalanced(root.right) if root.right else True)
        