# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def closestValue(self, root: Optional[TreeNode], target: float) -> int:
        gap = [float("inf")]
        res = [root.val]
        def dfs(node):
            if not node:
                return

            diff = abs(target - node.val)

            if diff <= gap[0]:
                gap[0] = diff
                res[0] = min(res[0], node.val)

            dfs(node.left)
            dfs(node.right)

        dfs(root)

        return res[0]
            