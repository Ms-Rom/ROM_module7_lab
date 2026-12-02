# Problem 2: Height & Size Toolkit

from collections import deque


class Node:
    """A single node of a binary tree."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """A binary tree identified by its root node."""
    def __init__(self, root_data):
        self.root = Node(root_data)


def size(node):
    """Number of nodes in the tree rooted at node."""
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def height(node):
    """Height in EDGES; empty tree -> -1, single node -> 0."""
    if node is None:
        return -1
    left_height = height(node.left)
    right_height = height(node.right)
    return 1 + max(left_height, right_height)


def iterative_size(root):
    """Number of nodes WITHOUT recursion (level-order walk with a counter)."""
    if root is None:
        return 0
    count = 0
    queue = deque([root])
    while queue:
        node = queue.popleft()
        count += 1                      # count every node we take out
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return count


# Same tree as Problem 1
tree = BinaryTree(15)
tree.root.left = Node(10)
tree.root.right = Node(25)
tree.root.left.left = Node(4)
tree.root.left.right = Node(12)
tree.root.right.left = Node(20)
tree.root.right.right = Node(30)
tree.root.left.left.left = Node(2)
tree.root.left.left.right = Node(6)

print("size =", size(tree.root))
print("height =", height(tree.root))
print("iterative size =", iterative_size(tree.root))
