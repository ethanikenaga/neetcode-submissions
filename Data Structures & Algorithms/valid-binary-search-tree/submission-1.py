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
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if node.left:
                if node.left.val >= node.val:
                    return False
                else:
                    queue.append(node.left)
            if node.right:
                if node.right.val <= node.val:
                    return False
                else:
                    queue.append(node.right)
        return True
        