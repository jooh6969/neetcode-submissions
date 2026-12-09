# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxSum = -float('inf')
        def dfs(node):
            nonlocal maxSum
            if not node:
                return 0
            leftSum = dfs(node.left)
            rightSum = dfs(node.right)
            currVal = node.val
            maxSum = max(
                maxSum,
                currVal,
                currVal + leftSum,
                currVal + rightSum,
                currVal + leftSum + rightSum
            )
            returnVal = max(currVal, currVal + leftSum, currVal + rightSum)
            return returnVal
        dfs(root)
        return maxSum
