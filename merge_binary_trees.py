class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def merge_trees(t1, t2):
    """
    Given two binary trees, merges them into a single binary tree.
    Overlapping nodes' values are summed up.
    """
    if not t1:
        return t2
    if not t2:
        return t1
    
    # Merge current node
    merged = TreeNode(t1.val + t2.val)
    
    # Recursively merge left and right subtrees
    merged.left = merge_trees(t1.left, t2.left)
    merged.right = merge_trees(t1.right, t2.right)
    
    return merged

def print_tree_preorder(root):
    if not root:
        return
    print(root.val, end=" ")
    print_tree_preorder(root.left)
    print_tree_preorder(root.right)

if __name__ == "__main__":
    # Create Tree 1
    t1 = TreeNode(1)
    t1.left = TreeNode(3, TreeNode(5))
    t1.right = TreeNode(2)
    
    # Create Tree 2
    t2 = TreeNode(2)
    t2.left = TreeNode(1, None, TreeNode(4))
    t2.right = TreeNode(3, None, TreeNode(7))
    
    print("Merging trees...")
    merged_tree = merge_trees(t1, t2)
    
    print("Pre-order traversal of the newly merged tree:")
    print_tree_preorder(merged_tree)
    print()
