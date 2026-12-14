# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return None
        #queue has to have a boundary to prevent cases like 0 -> 1000 -> -1
        queue = deque([(root, float("-inf"), float("inf"))])
        while queue:
            node, lb, rb = queue.popleft()
            if not (lb < node.val < rb):
                return False
            if node.left:
                queue.append((node.left, lb, node.val))
            if node.right:
                queue.append((node.right, node.val, rb))
        return True
        