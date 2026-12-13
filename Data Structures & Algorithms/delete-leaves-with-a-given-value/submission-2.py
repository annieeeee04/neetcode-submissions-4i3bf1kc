# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        if not root:
            return None
        
        dummy = TreeNode(0, root)
        stack = [(root, dummy, 'L', False)]
        while stack:
            cur, prev, d, visited = stack.pop()
            if not cur:
                continue
            if not visited:
                stack.append([cur, prev, d, True])
                stack.append([cur.left, cur, 'L', False])
                stack.append([cur.right, cur, 'R', False])
            elif not cur.left and not cur.right and cur.val == target:
                if d == 'L':
                    prev.left = None
                else:
                    prev.right = None
                    
        return dummy.left