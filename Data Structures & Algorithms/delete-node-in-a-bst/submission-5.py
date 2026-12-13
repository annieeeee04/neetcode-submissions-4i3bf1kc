# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        dummy = TreeNode(0, root)
        parent, cur = dummy, root
        
        while cur and cur.val != key:
            if cur.val > key:
                parent, cur = cur, cur.left
            else:
                parent, cur = cur, cur.right
        
        if not cur: return root
        if not cur.left or not cur.right:
            child = cur.left or cur.right
            if parent.left is cur:
                parent.left = child
            else:
                parent.right = child
        else:
            pred, succ = cur, cur.right
            while succ.left:
                pred, succ = succ, succ.left
            cur.val = succ.val
            if pred is cur:
                pred.right = succ.right
            else:
                pred.left = succ.right
        return dummy.left