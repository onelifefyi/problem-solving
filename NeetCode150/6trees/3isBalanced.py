# https://leetcode.com/problems/balanced-binary-tree/

# I'll try to practice what I learnt from last problem
# it's not that deep, think about stuff

# approach
# for it to be balanced, I can calculate max left height, and max right height
# compare if it's less than one, return false

# This was the same as previous problem, instead of adding, just had to compare

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isBalanced(self, root):
        self.balanced = True
        self.dfs(root)
        return self.balanced

    def dfs(self, curr):
        if not curr: return 0
        left = self.dfs(curr.left)
        right = self.dfs(curr.right)
        if abs(left - right) > 1: self.balanced = False
        return 1 + max(left, right)
