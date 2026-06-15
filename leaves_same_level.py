class Solution:

    def check(self, root):

        leaf_level = [-1]

        def dfs(node, level):

            if not node:
                return True

            if not node.left and not node.right:

                if leaf_level[0] == -1:
                    leaf_level[0] = level

                return leaf_level[0] == level

            return (dfs(node.left, level + 1) and
                    dfs(node.right, level + 1))

        return 1 if dfs(root, 0) else 0