# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        q = deque()
        q.append(root)
        out = []
        
        while q:
            size = len(q)
            acc = []
            for _ in range(size):
                cur = q.popleft()
                acc.append(cur.val)
                if cur.left: q.append(cur.left)
                if cur.right: q.append(cur.right)
            out.append(acc)
        return out
