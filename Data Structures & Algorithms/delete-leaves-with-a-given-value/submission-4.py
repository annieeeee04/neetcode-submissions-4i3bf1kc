# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        dummy = TreeNode(0, root)
        prev = dummy

        stack = [(root, prev, False)]
        while stack:
            cur, prev, visited = stack.pop()
            if not cur:
                continue
            if visited:
                if not cur.left and not cur.right and cur.val == target:
                    if prev.left is cur:
                        prev.left = None
                    else:
                        prev.right = None
            else:
                stack.append((cur, prev, True))
                stack.append((cur.left, cur, False))
                stack.append((cur.right, cur, False))
        
        return dummy.left