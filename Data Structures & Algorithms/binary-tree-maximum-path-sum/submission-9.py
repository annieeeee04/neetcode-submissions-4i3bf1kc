# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float('-inf')
        stack = [(root, False)]
        gain = {None: 0}
        while stack:
            node, visited = stack.pop()
            if not node: continue
            if visited:
                l = max(0, gain[node.left])
                r = max(0, gain[node.right])
                best = max(best, l + r + node.val)
                gain[node] = max(l, r) + node.val
            else:
                stack.append((node, True))
                stack.append((node.left, False))
                stack.append((node.right, False))
        return best