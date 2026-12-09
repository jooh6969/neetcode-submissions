# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        def levelOrder(root: Optional[TreeNode]) -> List[List[int]]:
            ans = []
            def dfs(node, depth):
                if not node:
                    return
                if depth == len(ans):
                    ans.append([])
                ans[depth].append(node.val)
                # changing this order changes the order of traversal
                dfs(node.left, depth + 1)
                dfs(node.right, depth + 1)
                return
            dfs(root, 0)
            return ans
        lst = levelOrder(root)
        ans = []
        for elem in lst:
            ans.append(elem[-1])
        return ans