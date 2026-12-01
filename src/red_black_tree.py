# Convention: black = False, red = True
class _Node:
    def __init__(self, key, color=True, parent=None, left=None, right=None):
        self.key = key
        self.color = color
        self.parent = parent
        self.left = left
        self.right = right

class RedBlackTree:
    def __init__(self):
        self.root = None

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
        # left, right, color, already done by _Node default constructor
        
        self._insert_fixup(inserted)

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

    # precondition: node is not self.root
    def _sibling(self, node):
        parent = node.parent
        if parent.left is node:
            return parent.right
        else:
            return parent.left

    def _insert_fixup(self, node):
        node = self._insert_fixup_a(node)
        if node is not self.root and node.parent.color: # (node.parent.color is red)
            node = self._insert_fixup_b(node)
            self._insert_fixup_c(node)
        self.root.color = False

    def _insert_fixup_a(self, node):
        while node is not self.root and node.parent.color: # (node.parent.color is red)
            uncle = self._sibling(node.parent)
            if uncle is None or (not uncle.color): # uncle.color is black
                return node
            node.parent.color = False
            uncle.color = False
            node = node.parent.parent
            node.color = True

        return node

    # precondition: node and node.parent are red, and the uncle is black
    def _insert_fixup_b(self, node):
        parent = node.parent
        grandparent = parent.parent
        if node is parent.right and parent is grandparent.left:
            node = parent
            self._left_rotate(parent)
        elif node is parent.left and parent is grandparent.right:
            node = parent
            self._right_rotate(parent)

        return node

    # precondition: z, z.parent red; uncle black; z an outside grandchild
    def _insert_fixup_c(self, node):
        parent = node.parent
        grandparent = parent.parent
        if node is parent.left and parent is grandparent.left:
            self._right_rotate(grandparent)
        else:
            self._left_rotate(grandparent)
        
        parent.color = False
        grandparent.color = True

    def _left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left is not None:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _right_rotate(self, x):
        y = x.left
        x.left = y.right
        if y.right is not None:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.right = x
        x.parent = y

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

    def search(self, key):
        def _search(node, key):
            while node is not None and key != node.key:
                if key < node.key:
                    node = node.left
                else:
                    node = node.right
            return node

        return _search(self.root, key)

    def _tree_min(self, node):
        while node.left is not None:
            node = node.left
        return node

    # precondition: key is the key of at least one node in tree
    def delete(self, key):
        node = self.search(key)            

        color = node.color
        if node.left is None:
            x = node.right
            parent = node
            self._transplant(node, x)
        elif node.right is None:
            x = node.left
            parent = node
            self._transplant(node, x)
        else:
            y = self._tree_min(node.right)
            color = y.color
            x = y.right
            parent = y
            if y.parent is node:
                if x is not None:
                    x.parent = y
            else:
                self._transplant(y, x)
                y.right = node.right
                y.right.parent = y
            self._transplant(node, y)
            y.left = node.left
            y.left.parent = y
            y.color = node.color
        if not color: # node color is black
            self._delete_fixup(x, parent)

    def _transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        if v is not None:
            v.parent = u.parent

    def _delete_fixup(self, node, parent):
        while node is not self.root and (node is None or not node.color):
            if node is parent.left:
                sibling = parent.right
                if sibling is not None and sibling.color:
                    sibling.color = False
                    parent.color = True
                    self._left_rotate(parent)
                    sibling = parent.right
                if sibling is None or ((sibling.left is None or not sibling.left.color) and (sibling.right is None or not sibling.right.color)):
                    if sibling is not None: 
                        sibling.color = True
                    node = parent
                    parent = node.parent
                else:
                    if sibling.right is None or not sibling.right.color:
                        sibling.left.color = False
                        sibling.color = True
                        self._right_rotate(sibling)
                        sibling = parent.right
                    sibling.color = parent.color
                    parent.color = False
                    sibling.right.color = False
                    self._left_rotate(parent)
                    node = self.root
            else:
                sibling = parent.left
                if sibling is not None and sibling.color:
                    sibling.color = False
                    parent.color = True
                    self._right_rotate(parent)
                    sibling = parent.left
                if sibling is None or ((sibling.left is None or not sibling.left.color) and (sibling.right is None or not sibling.right.color)):
                    if sibling is not None:
                        sibling.color = True
                    node = parent
                    parent = node.parent
                else:
                    if sibling.left is None or not sibling.left.color:
                        sibling.right.color = False
                        sibling.color = True
                        self._left_rotate(sibling)
                        sibling = parent.left
                    sibling.color = parent.color
                    parent.color = False
                    sibling.left.color = False
                    self._right_rotate(parent)
                    node = self.root 
        if node is not None:        
            node.color = False