# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        q = deque([root])
        retList = []
        while q:
            qLen = len(q)
            for i in range(qLen):
                n = q.popleft()
                if i == 0:
                    retList.append(n.val)
                if n.right:
                    q.append(n.right)
                if n.left:
                    q.append(n.left)
                
        return retList
        
