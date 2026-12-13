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
        # 0 or 1 child
        if not cur.left or not cur.right:
            child = cur.left or cur.right
            if cur is parent.left:
                parent.left = child
            else:
                parent.right = child
        # 2 children, pred & succ
        # case1: right sub with no left children, 
        #        cur.val = succ.val
        #        pred.right = succ.right
        # case2: right sub has left children -> pred has been updated
        #        cur.cal = succ.val
        #        pred.left = succ.right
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
        