# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        curr = root
        levels = []
        q = collections.deque()
        q.append(root)
        while q:
            qLen = len(q)
            level = []
            for i in range(qLen):
                node = q.popleft()
                if node:
                    val = node.val
                    level.append(val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                levels.append(level)
        
        res = []
        print(levels)
        for l in levels:
            res.append(l[-1])
        return res
            


        