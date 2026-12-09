# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def helper(node)-> int:
            if not node:
                return 0
            return 1 + helper(node.left) + helper(node.right)
        left_nodes = helper(root.left)
        right_nodes = helper(root.right)
        if k == left_nodes + 1:
            return root.val
        elif k < left_nodes + 1:
            return self.kthSmallest(root.left, k)
        else:
            return self.kthSmallest(root.right, k - left_nodes - 1)