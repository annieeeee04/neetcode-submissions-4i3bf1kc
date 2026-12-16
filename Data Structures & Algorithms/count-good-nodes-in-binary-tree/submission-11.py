# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = [(root, float('-inf'))]
        cnt = 0
        while stack:
            cur, maxSofar = stack.pop()
            if cur.val >= maxSofar:
                maxSofar = cur.val
                cnt += 1
            
            if cur.right: 
                stack.append((cur.right, maxSofar))
            if cur.left:
                stack.append((cur.left, maxSofar))
        return cnt