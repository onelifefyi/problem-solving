# https://leetcode.com/problems/diameter-of-binary-tree/

# the actual implementation isn't that hard if I think about it
# at each node, I need to find maxheight(left) + maxheight(right), keeping track of max value
# another key thing is what's returned, that's max height from each node dfs()
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_height = 0
        self.dfs(root)
        return self.max_height

    def dfs(self, curr):
        if not curr: return 0
        left = self.dfs(curr.left)
        right = self.dfs(curr.right)
        self.max_height = max(self.max_height, left + right)
        return 1 + max(left, right)
