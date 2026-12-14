# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque([(root, 1)])
        curr = 1
        res = []
        currentList = []
        while queue:
            node, height = queue.popleft()
            if node.left:
                queue.append((node.left, 1+height))
            if node.right:
                queue.append((node.right, 1+height))
            if height == curr:
                currentList.append(node.val)
            else:
                res.append(currentList)
                currentList = [node.val]
                curr += 1
        res.append(currentList)
        return res
        