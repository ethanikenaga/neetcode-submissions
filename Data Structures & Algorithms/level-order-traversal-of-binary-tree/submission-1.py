# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        pairs = [(root, 1)]
        queue = deque(pairs)
        currentLevel = 1
        temp = []
        res = []
        while queue:
            node, level = queue.popleft()
            if node is None:
                continue
            if currentLevel == level:
                if node:
                    temp.append(node.val)
            else:
                res.append(temp)
                temp = []
                temp.append(node.val)
                currentLevel += 1
            if node.left:
                queue.append((node.left,1+level))
            if node.right:
                queue.append((node.right,1+level))
        if len(temp) != 0:
            res.append(temp)
        return res
        