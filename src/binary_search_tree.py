# Regular/normal binary search tree for performance analysis compared to RedBlackTree
class _Node:
    def __init__(self, key, parent=None, left=None, right=None):
        self.key = key
        self.parent = parent
        self.left = left
        self.right = right

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def search(self, key):
        def _search(node, key):
            while node is not None and key != node.key:
                if key < node.key:
                    node = node.left
                else:
                    node = node.right
            return node

        return _search(self.root, key)

    # Returns inorder (sorted) list of keys from tree
    def traverse(self):
        def _traverse(node):
            list = []
            if node is not None:
                list.extend(_traverse(node.left))
                list.append(node.key)
                list.extend(_traverse(node.right))
            return list

        return _traverse(self.root)
    
    def insert(self, key):
        inserted = _Node(key)
        parent = self._locate_parent(inserted)
        inserted.parent = parent

        if parent is None:
            self.root = inserted
        elif inserted.key < parent.key:
            parent.left = inserted
        else:
            parent.right = inserted

    def _locate_parent(self, node):
        if self.root is None:
            return None
        
        parent = None
        current = self.root
        while current is not None: # current is not a leaf
            parent = current
            if node.key < current.key:
                current = current.left
            else:
                current = current.right
        return parent

    # precondition: key is the key of at least one node in tree
    def delete(self, key):
        node = self.search(key)            

        if node.left is None:
            self._transplant(node, node.right)
        elif node.right is None:
            self._transplant(node, node.left)
        else:
            y = self._tree_min(node.right)
            if y is not node.right:
                self._transplant(y, y.right)
                y.right = node.right
                y.right.parent = y
            self._transplant(node, y)
            y.left = node.left
            y.left.parent = y

    def _transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        if v is not None:
            v.parent = u.parent

    def _tree_min(self, node):
        while node.left is not None:
            node = node.left
        return node
