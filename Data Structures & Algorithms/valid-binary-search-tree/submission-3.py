# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        frontier = [(root, float("-inf"), float("inf"))]
        
        while frontier:
            next_ = []

            for node, lo, hi in frontier:
                if not lo < node.val < hi:
                    return False

                if node.left:
                    next_.append((node.left, lo, node.val))
                
                if node.right:
                    next_.append((node.right, node.val, hi))
                
            frontier = next_

        return True
