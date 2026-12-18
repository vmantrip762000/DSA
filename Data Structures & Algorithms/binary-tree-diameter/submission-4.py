# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0
        def dfs(curr):# returns length(an integer)
            if not curr:
                return 0
            left = dfs(curr.left) #return and store length of left sub tree
            right = dfs(curr.right) #return and store length of right sub tree

            self.res = max(self.res, left + right)

            return 1 + max(left, right)
            
        dfs(root)
        return self.res
        