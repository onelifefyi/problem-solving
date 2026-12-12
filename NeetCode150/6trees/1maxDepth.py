# https://leetcode.com/problems/maximum-depth-of-binary-tree/

# approach:
# had to look at solution
# the key is that the max depth is going to be either from left subtree or right subtree
# need to look at left or right subtree for each node, keeping track of max

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# class Solution:
#     def maxDepth(self, root) -> int:
#         return self.dfs(root, 0)

#     def dfs(self, root, height) -> int:
#         if not root: return height
#         height += 1
#         return max(self.dfs(root.left, height), self.dfs(root.right, height))

# more elegant
class Solution:
    def maxDepth(self, root) -> int:
        if not root: return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))