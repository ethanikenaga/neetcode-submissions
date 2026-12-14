# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        #(node, currentMax)
        queue = deque([(root, root.val)])
        res = 1
        while queue:
            node, currMax = queue.popleft()
            if node.left:
                if node.left.val >= currMax:
                    res += 1
                    queue.append((node.left, node.left.val))
                else:
                    queue.append((node.left, currMax))
            if node.right:
                if node.right.val >= currMax:
                    res += 1
                    queue.append((node.right, node.right.val))
                else:
                    queue.append((node.right, currMax))
        return res