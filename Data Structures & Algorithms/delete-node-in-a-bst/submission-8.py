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
            parent = cur
            if cur.val > key:
                cur = cur.left
            else:
                cur = cur.right
        if not cur: return root # not found

        # found target cur, with 1 child
        if not cur.left or not cur.right:
            child = cur.left or cur.right
            if cur == parent.left:
                parent.left = child
            else:
                parent.right = child
        
        # found target cur, with 2 children
        else:
            pred, succ = cur, cur.right
            while succ.left:
                pred = succ
                succ = succ.left
            cur.val = succ.val
            if pred == cur:
                pred.right = succ.right
            else:
                pred.left = succ.right

        return dummy.left
