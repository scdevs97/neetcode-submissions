# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        retList = []
        q = deque([(root, 0)])
        while len(q) > 0:
            node, level = q.popleft()
            if level == len(retList):
                retList.append([node.val])
            else:
                retList[level].append(node.val)
            
            if node.left:
                q.append((node.left, level + 1))
            if node.right:
                q.append((node.right, level + 1))

        return retList