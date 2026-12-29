# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        """
        DP Postorder Traversal
        Time: O(n)
        Space: O(h) = O(log n), recursive stack space
        """
        self.res = float("-inf")

        def dfs(node: TreeNode | None) -> int:
            if node is None:
                return 0

            # find best subpath from child nodes
            # cap at 0, to avoid negative paths
            left = max(dfs(node.left), 0)
            right = max(dfs(node.right), 0)

            # update max result using the node as the turning point
            self.res = max(
                self.res,
                left + node.val + right
            )

            # Return best path using current node so parent can use it
            # only use best of left/right as path cannot reuse nodes
            return node.val + max(left, right)

        dfs(root)
        return self.res
        