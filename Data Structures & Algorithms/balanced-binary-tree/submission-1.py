# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def height(node) -> int: # returns the height of tree
            if not node:
                return 0
            return 1 + max(height(node.left), height(node.right))
        
        left_height = height(root.left)
        right_height = height(root.right)
        diff = left_height - right_height
        return -1 <= diff <= 1 and self.isBalanced(root.left) and self.isBalanced(root.right)

