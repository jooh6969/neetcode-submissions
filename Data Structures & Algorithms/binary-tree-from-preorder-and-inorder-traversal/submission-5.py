# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        idx_map = {val: i for i, val in enumerate(inorder)}

        def dfs(pre_start, pre_end, in_start, in_end):
            if pre_start > pre_end: # no elements to process
                return None

            root_val = preorder[pre_start]
            root = TreeNode(root_val)

            root_idx = idx_map[root_val]

            left_size = root_idx - in_start

            root.left = dfs(
                pre_start + 1,
                pre_start + left_size,
                in_start,
                root_idx - 1
            )

            root.right = dfs(
                pre_start + left_size + 1,
                pre_end,
                root_idx + 1,
                in_end
            )

            return root

        return dfs(0, len(preorder) - 1, 0, len(inorder) - 1)