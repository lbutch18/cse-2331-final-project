# convention: black = False, red = True
class _Node:
    def __init__(self, value, color, parent=None, left=None, right=None):
        self.value = value
        self.color = color
        self.parent = parent
        self.left = left
        self.right = right

class RedBlackTree:

    def __init__(self):
        self.root = None