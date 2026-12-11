# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getLonelyNodes(self, root: Optional[TreeNode]) -> List[int]:
        lonely = []

        def dfs(node):
            if not node:
                return

            if not node.left and not node.right:
                return
            
            if node.left and not node.right:
                lonely.append(node.left)

            if node.right and not node.left:
                lonely.append(node.right)

            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return lonely

            