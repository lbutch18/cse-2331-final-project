# Red Black Tree
This codebase implements a red-black tree data structure, a binary search tree that uses the following properties to ensure it remains balanced so insertion, deletion, and search are expected to run in O(logn):
- Each node's color is either red or black
- The tree's root is black
- Every leaf is None and black
- If a node is red, then both its children are black
- For each node, all simple paths from that node to a leaf contain the
same number of black nodes.
The class RedBlackTree implementing these algorithms is in src/red_black_tree.py.

This codebase also includes unit and integration tests, performance analysis, and visualization functionality for the red-black tree data structure.
Install the dependencies needed for tests and visualization with "pip install -r requirements.txt".

## Design and Algorithms

### Design
RedBlackTree was implemented using python's None as the equaivalent of the supplied psuedocode's NIL to represent leaf nodes. As a result, insertion and deletion algorithms needed to be updated to guard against accessing a None node (as opposed to the psuedocode where NIL is accessed) and, for deletion, supply the parent node to the _delete_fixup helper. Short circuit evaluation is commonly used to prevent accessing None, especially when logic involves a node's color.

A custom _Node class was implemented to allow for simple creation and abstraction of nodes, tracking each _Node's key, parent, color, left child, and right child.

### Insertion
##### insert(self, key)
Insertion follows the supplied psuedocode (with the updates guarding against None), first using the algorithm to insert a node into a typical binary search tree. Then, the inserted node is colored red and given two None children (via the _Node constructor's defaults). Then, the _insert_fixup function rectifies any violations to the above tree properties, keeping the tree self-balancing. 

### Search
##### search(self, key) returns _Node or None if not found
Search was implemented iteratively (as opposed to recursively) to avoid potential recursion stack limits imposed by python when working with large trees.

The algorithm simply chooses to travel to the left or right node based on the value being searched for until either a node is found with the correct key or a leaf node is reached (returning None)

### Deletion
##### delete(self, key)

Deletion follows the supplied psuedocode (with the updates guarding against None), with the exception of using a key instead of a node to delete, making it easier for potential callers to interact with the red black tree. After finding the node to delete, typical binary search tree deletion is performed. Properties are only affected by this deletion when the deleted node was black, so _delete_fixup is called to fix those issues only in that case. For the following situations where the deleted node was black, the needed rotations and recolorings are performed to restore the properties: the deleted node's child's sibling is red, the child's sibling is black with two black children, the child's sibling is black with near child red and far child black, or the child's sibling is black with the far child red.

### Traversal
##### traverse(self) returns list
Traversal was implemented as a recursive inorder traversal (sorted order) for ease of implementation and to align with one potential use of a binary search tree, sorting. 

The algorithm gets combines the traversal of the left subtree, the current node's value, and the traversal of the right subtree (in that order).