# Problem 3: BST from Scratch


class Node:
    """A single node of a binary search tree."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):
        """Insert key and return the (possibly new) root."""
        if root is None:
            return Node(key)                          # empty spot found
        if key < root.data:
            root.left = self._insert(root.left, key)
        elif key > root.data:
            root.right = self._insert(root.right, key)
        return root                                   # duplicates are ignored

    def search(self, key):
        return self._search(self.root, key) is not None   # True or False

    def _search(self, root, key):
        """Return the node containing key, or None if absent."""
        if root is None or root.data == key:
            return root
        if key < root.data:
            return self._search(root.left, key)       # smaller -> go left
        return self._search(root.right, key)          # larger -> go right

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _min_value_node(self, node):
        """Leftmost node of a subtree = smallest key."""
        current = node
        while current.left:
            current = current.left
        return current

    def _delete(self, root, key):
        if root is None:
            return None
        if key < root.data:
            root.left = self._delete(root.left, key)
        elif key > root.data:
            root.right = self._delete(root.right, key)
        else:                                         # found the node to delete
            # Case 1 & 2: zero or one child
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            # Case 3: two children
            successor = self._min_value_node(root.right)
            root.data = successor.data
            root.right = self._delete(root.right, successor.data)
        return root

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)              # 1. left subtree
        result.append(node.data)                      # 2. root
        self._inorder(node.right, result)             # 3. right subtree


if __name__ == "__main__":
    bst = BST()
    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)
    print(bst.inorder())    # line A
    print(bst.search(35))   # line B
    print(bst.search(99))   # line C
    bst.delete(20)          # leaf
    bst.delete(40)          # two children
    print(bst.inorder())    # line D
