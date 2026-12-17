# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, path_max):
            if not node: return 0
            if node.val >= path_max:
                count = 1
            else:
                count = 0
            path_max = max(path_max, node.val)
            return count + dfs(node.left, path_max) + dfs(node.right, path_max)
        return dfs(root, float('-inf'))
        