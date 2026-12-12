# https://leetcode.com/problems/subtree-of-another-tree/

# approach
# the same as last problem, but now check at each value
# can do bfs and compare for each node
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from collections import deque
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if self.isSameTree(node, subRoot): return True
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        return False

    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p and not q: return True
        if (not p and q) or (not q and p) or (p.val != q.val): return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
