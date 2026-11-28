"""
Tree Traversal: a binary tree node has a value, a left child and a right child.
DFS orders (recursion): preorder = node, left, right | inorder = left, node, right |
postorder = left, right, node.   BFS order (queue): level order.   Time O(n).
"""

from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


def level_order(root):
    if root is None:
        return []
    queue, result = deque([root]), []
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def bst_insert(root, value):               # BST: left < node < right
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = bst_insert(root.left, value)
    else:
        root.right = bst_insert(root.right, value)
    return root


def bst_search(root, value):
    while root:
        if value == root.value:
            return True
        root = root.left if value < root.value else root.right   # skip half the tree
    return False


if __name__ == "__main__":
    #        A
    #       / \
    #      B   C
    #     / \
    #    D   E
    root = Node("A")
    root.left, root.right = Node("B"), Node("C")
    root.left.left, root.left.right = Node("D"), Node("E")
    assert preorder(root) == ["A", "B", "D", "E", "C"]
    assert inorder(root) == ["D", "B", "E", "A", "C"]
    assert postorder(root) == ["D", "E", "B", "C", "A"]
    assert level_order(root) == ["A", "B", "C", "D", "E"]
    assert height(root) == 3
    assert preorder(None) == [] and level_order(None) == [] and height(None) == 0
    bst = None
    for number in [5, 3, 7, 2, 4]:
        bst = bst_insert(bst, number)
    assert inorder(bst) == [2, 3, 4, 5, 7]           # inorder of a BST is sorted
    assert bst_search(bst, 4) is True
    assert bst_search(bst, 6) is False
    print("Tree traversal: all checks passed")