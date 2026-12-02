# Problem 1: Build the tree and print its traversals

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


def inorder(node):
    if node is None:
        return
    inorder(node.left)              # 1. left subtree
    print(node.data, end=' ')       # 2. root
    inorder(node.right)             # 3. right subtree


def preorder(node):
    if node is None:
        return
    print(node.data, end=' ')       # 1. root first
    preorder(node.left)             # 2. left subtree
    preorder(node.right)            # 3. right subtree


def postorder(node):
    if node is None:
        return
    postorder(node.left)            # 1. left subtree
    postorder(node.right)           # 2. right subtree
    print(node.data, end=' ')       # 3. root last


def level_order(root):
    if root is None:
        return
    queue = deque([root])
    while queue:
        node = queue.popleft()      # take the oldest node in the queue
        print(node.data, end=' ')
        if node.left:
            queue.append(node.left)     # enqueue left child first...
        if node.right:
            queue.append(node.right)    # ...then right child


# Building the tree by hand
tree = BinaryTree(15)
tree.root.left = Node(10)
tree.root.right = Node(25)
tree.root.left.left = Node(4)
tree.root.left.right = Node(12)
tree.root.right.left = Node(20)
tree.root.right.right = Node(30)
tree.root.left.left.left = Node(2)
tree.root.left.left.right = Node(6)

# Print each traversal on its own line
print("Inorder:     ", end='')
inorder(tree.root)
print()

print("Preorder:    ", end='')
preorder(tree.root)
print()

print("Postorder:   ", end='')
postorder(tree.root)
print()

print("Level-order: ", end='')
level_order(tree.root)
print()
