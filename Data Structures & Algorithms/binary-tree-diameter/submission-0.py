# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def height(node: TreeNode):
    return max(1 + (height(node.left) if node.left else 0), 1 + (height(node.right) if node.right else 0))

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        h_l = height(root.left) if root.left else 0
        h_r = height(root.right) if root.right else 0

        return max(h_l + h_r, self.diameterOfBinaryTree(root.left) if root.left else 0, self.diameterOfBinaryTree(root.right) if root.right else 0)


        