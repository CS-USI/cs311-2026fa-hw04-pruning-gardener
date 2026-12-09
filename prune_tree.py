# Homework 4: The Pruning Gardener - starter.
#
# Complete delete, count_nodes, and kth_smallest below. TreeNode and
# insert are already provided - don't change them. See
# HW4_The_Pruning_Gardener.md, Part B, for the full requirements.


class TreeNode:
    __slots__ = ("key", "left", "right")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    # Given: standard BST insert. Don't change.
    if root is None:
        return TreeNode(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def delete(root, key):
    # Recursively delete `key` from the subtree rooted at `root`.
    # Return the new subtree root. Handle all three cases from Part A,
    # Question 1 (leaf, one child, two children - via inorder
    # successor). Deleting a key not present should leave the tree
    # unchanged.
    # TODO
    raise NotImplementedError


def count_nodes(root):
    # Recursively return the number of nodes in the subtree rooted at `root`.
    # TODO
    raise NotImplementedError


def kth_smallest(root, k):
    # Return the k-th smallest key (1-indexed) in the subtree rooted at
    # `root`, using count_nodes on subtrees to navigate directly instead
    # of a full inorder traversal. Return None if k is out of range.
    # TODO
    raise NotImplementedError
