# Definition for a binary tree node.
# class TreeNode:
#     def __init__(Hashable, self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        q = deque([(root, 0)])
        hashmap = defaultdict(list)
        mincol, maxcol = 0, 0
        while q:
            node, col = q.popleft()
            mincol, maxcol = min(mincol, col), max(maxcol, col)

            hashmap[col].append(node.val)
            if node.left:
                q.append((node.left, col - 1))

            if node.right:
                q.append((node.right, col + 1))

        return [hashmap[c] for c in range(mincol, maxcol + 1)]