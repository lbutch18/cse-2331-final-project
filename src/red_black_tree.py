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
        parent = None
        current = self.root
        while current.left is not None and current.right is not None: # current is not a leaf
            y = current
            if node.value < current.value:
                current = current.left
            else:
                current = current.right
        return parent

    # precondition: node is not self.root
    def _sibling(node):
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
            if not uncle.color: # uncle.color is black
                return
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

    def _left_rotate(self, node):
        pass

    def _right_rotate(self, node):
        pass