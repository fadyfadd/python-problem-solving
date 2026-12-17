from __future__ import annotations


class TreeNode:
    def __init__(
        self,
        val: float,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


class BinarySearchTreeValidator:
    def is_valid_bst(self, root: TreeNode | None) -> bool:
        """Return True if the binary tree rooted at `root` is a valid BST."""
        return self._validate(root, -inf, inf)

    def _validate(
        self, node: TreeNode | None, min_val: float, max_val: float
    ) -> bool:
        if node is None:
            return True

        # Strict bounds enforce distinct keys; use `<` and `>` if duplicates are allowed
        if not (min_val < node.val < max_val):
            return False

        return self._validate(node.left, min_val, node.val) and self._validate(
            node.right, node.val, max_val
        )



import unittest
from math import inf



class UnitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.validator = BinarySearchTreeValidator()

    def test_empty_tree_is_valid(self) -> None:
        self.assertTrue(self.validator.is_valid_bst(None))

    def test_single_node_tree_is_valid(self) -> None:
        root = TreeNode(42)
        self.assertTrue(self.validator.is_valid_bst(root))

    def test_balanced_valid_bst(self) -> None:

        root = TreeNode(
            5,
            TreeNode(3, TreeNode(1), TreeNode(4)),
            TreeNode(8, TreeNode(6), TreeNode(10)),
        )
        self.assertTrue(self.validator.is_valid_bst(root))

    def test_left_skewed_and_right_skewed_bsts(self) -> None:
        left_skewed = TreeNode(30, TreeNode(20, TreeNode(10)))
        right_skewed = TreeNode(10, None, TreeNode(20, None, TreeNode(30)))

        self.assertTrue(self.validator.is_valid_bst(left_skewed))
        self.assertTrue(self.validator.is_valid_bst(right_skewed))

    def test_deep_left_subtree_violating_ancestor_upper_bound(self) -> None:

        root = TreeNode(5, TreeNode(3, None, TreeNode(6)), TreeNode(8))
        self.assertFalse(self.validator.is_valid_bst(root))

    def test_deep_right_subtree_violating_ancestor_lower_bound(self) -> None:

        root = TreeNode(5, TreeNode(2), TreeNode(7, TreeNode(4)))
        self.assertFalse(self.validator.is_valid_bst(root))

    def test_duplicate_values_rejected_by_strict_bounds(self) -> None:
        dup_left = TreeNode(5, TreeNode(5), TreeNode(8))
        dup_right = TreeNode(5, TreeNode(2), TreeNode(5))

        self.assertFalse(self.validator.is_valid_bst(dup_left))
        self.assertFalse(self.validator.is_valid_bst(dup_right))

    def test_negative_and_floating_point_values(self) -> None:
        root = TreeNode(
            0.0,
            TreeNode(-2.5, TreeNode(-10.0), TreeNode(-0.5)),
            TreeNode(1.5, TreeNode(0.25), TreeNode(3.75)),
        )
        self.assertTrue(self.validator.is_valid_bst(root))


if __name__ == "__main__":
    unittest.main()
