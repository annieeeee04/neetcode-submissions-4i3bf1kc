# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        stack = [(root, False)]
        best = float('-inf')
        gain = {None : 0} # max path sum for current node

        while stack:
            cur, visited = stack.pop()
            if not cur:
                continue
            
            if visited:
                l = max(0, gain[cur.left])
                r = max(0, gain[cur.right])
                best = max(best, l + r + cur.val)
                gain[cur] = max(l, r) + cur.val
            else:
                stack.append((cur, True))
                stack.append((cur.left, False))
                stack.append((cur.right, False))
        return best