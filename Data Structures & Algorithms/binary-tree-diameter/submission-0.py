# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def maxDepth(node):
            if not node: 
                return 0
            node.val = 1 + max(maxDepth(node.left), maxDepth(node.right))
            return node.val
        maxDepth(root)

        self.maxDiameter = 0
        def dfs(node):
            if not node: 
                return 
            leftHight = node.left.val if node.left else 0
            rightHight = node.right.val if node.right else 0
            diameter = leftHight + rightHight
            self.maxDiameter = max(self.maxDiameter, diameter) 
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return self.maxDiameter

        
        