# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        queue = deque([(root, 0)])
        res = []
        curr = 0

        while queue:
            node, height = queue.popleft()
            if len(res) > height:
                res.pop()
            res.append(node.val)
            if node.left:
                queue.append((node.left, 1+height))
            if node.right:
                queue.append((node.right, 1+height))
        return res
            

        