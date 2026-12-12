# https://leetcode.com/problems/invert-binary-tree/

# approach
# intuition: need to use some recursive method
# for each child, swap the right and left subtree
# remember to resolve the tree before passing

# time O(n) passing each node once | space O(h), where h is the height of the tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def invertTree(self, root):
        if not root: return root
        # root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        # while the line above is cool and it works, implementing language agnostic solution below
        left = self.invertTree(root.right)
        right = self.invertTree(root.left)
        root.left = left
        root.right = right
        return root
