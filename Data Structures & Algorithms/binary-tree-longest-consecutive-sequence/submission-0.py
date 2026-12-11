# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=, NoDefault0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def longestConsecutive(self, root: Optional[TreeNode]) -> int:
        
        def dfs(node):
            if not node.left and not node.right:
                return 1, node.val

            length = 1
            if node.left:
                left, leftval = dfs(node.left)
                if leftval - 1 == node.val:
                    left += 1
                length = max(length, left)

            if node.right:
                right, rightval = dfs(node.right)
                if rightval - 1 == node.val:
                    right += 1
                length = max(length, right)

            return length, node.val

        final_len, value = dfs(root)

        return final_len
            

