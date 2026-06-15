class Solution:
    def isBST(self, root):

        def solve(node, low, high):
            if not node:
                return True

            if not (low < node.data < high):
                return False

            return (solve(node.left, low, node.data) and
                    solve(node.right, node.data, high))

        return solve(root, float('-inf'), float('inf'))