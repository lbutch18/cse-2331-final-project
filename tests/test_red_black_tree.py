from src.red_black_tree import RedBlackTree

# HELPERS
def _insert_from_key_list(tree, key_list):
    for key in key_list:
        tree.insert(key)

def _assert_node(node, key, color, parent, left_key, right_key):
    assert node.key == key
    assert node.parent is parent
    if node.left is not None:
        assert node.left.key == left_key
    else:
        assert left_key is None
    if node.right is not None:
        assert node.right.key == right_key
    else:
        assert right_key is None
    assert node.color is color

def _assert_red_black_properties(tree):
    # colors can only be red or black by design convention (boolean)
    assert _root_black(tree)
    # leaves are NIL (None) and black by definition
    assert _red_nodes_children_black(tree)
    assert _simple_paths_equal_num_black_nodes(tree)

def _root_black(tree):
    return not tree.root.color

def _red_nodes_children_black(tree):
    if tree.root is None:
        return True # leaves are black by definition

    if tree.root.color and ((tree.root.left is not None and tree.root.left.color) or (tree.root.right is not None and tree.root.right.color)): # if node is red and at least one child red
        return False

    left = RedBlackTree()
    left.root = tree.root.left
    right = RedBlackTree()
    right.root = tree.root.right

    return _red_nodes_children_black(left) and _red_nodes_children_black(right)

def _simple_paths_equal_num_black_nodes(tree):
    def _count_black_height(node):
        if node is None:
            return 1

        count = 0
        if not node.color: # if node is black
            count += 1

        return count + _count_black_height(node.left)

    if tree.root is None:
        return True

    left = RedBlackTree()
    left.root = tree.root.left
    right = RedBlackTree()
    right.root = tree.root.right

    if _count_black_height(left.root) != _count_black_height(right.root):
        return False

    return _simple_paths_equal_num_black_nodes(left) and _simple_paths_equal_num_black_nodes(right)


class TestRedBlackTree:
    ### UNIT TESTS
    
    # CONSTRUCTOR
    # Ensure constructor creates empty tree (root is None)
    def test_constructor(self):
        test_tree = RedBlackTree()

        assert test_tree.root is None

    # INSERT()
    def test_insert_only_root(self):
        test_tree = RedBlackTree()
        test_tree.insert(0)

        _assert_node(test_tree.root, 0, False, None, None, None)

    def test_insert_two_nodes(self):
        test_tree = RedBlackTree()
        _insert_from_key_list(test_tree, [1, 2])

        _assert_node(test_tree.root, 1, False, None, None, 2)
        _assert_node(test_tree.root.right, 2, True, test_tree.root, None, None)

    def test_insert_three_nodes(self):
        test_tree = RedBlackTree()
        _insert_from_key_list(test_tree, [1, 2, 3])

        _assert_node(test_tree.root, 2, False, None, 1, 3)
        _assert_node(test_tree.root.left, 1, True, test_tree.root, None, None)
        _assert_node(test_tree.root.right, 3, True, test_tree.root, None, None)

    def test_insert_six_nodes(self): 
        test_tree = RedBlackTree()
        expected_nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, expected_nodes)

        _assert_red_black_properties(test_tree)
        actual_nodes = test_tree.traverse()
        assert sorted(expected_nodes) == actual_nodes

    # TRAVERSE()

    def test_traverse_empty_tree(self):
        test_tree = RedBlackTree()
        expected_list = []

        actual_list = test_tree.traverse()
        assert actual_list == expected_list

    def test_traverse_empty_tree_only_root(self):
        test_tree = RedBlackTree()
        test_tree.insert(0)
        expected_list = [0]

        actual_list = test_tree.traverse()
        assert actual_list == expected_list

    def test_traverse_large_tree(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, nodes)
        expected_list = sorted(nodes)

        actual_list = test_tree.traverse()
        assert actual_list == expected_list

    # SEARCH()

    def test_search_empty(self):
        test_tree = RedBlackTree()

        assert test_tree.search(0) is None
    
    def test_search_one_expect_found(self):
        test_tree = RedBlackTree()
        test_tree.insert(0)

        assert test_tree.search(0) is test_tree.root
    
    def test_search_one_none(self):
        test_tree = RedBlackTree()
        test_tree.insert(0)

        assert test_tree.search(2) is None 
    
    def test_search_many_expect_found_middle(self):
        test_tree = RedBlackTree()
        _insert_from_key_list(test_tree, [41, 38, 31, 12, 19, 8])

        assert test_tree.search(31) is test_tree.root.left.right 

    def test_search_many_expect_found_right(self):
        test_tree = RedBlackTree()
        _insert_from_key_list(test_tree, [41, 38, 31, 12, 19, 8])

        assert test_tree.search(41) is test_tree.root.right 

    def test_search_many_none(self):
        test_tree = RedBlackTree()
        _insert_from_key_list(test_tree, [41, 38, 31, 12, 19, 8])

        assert test_tree.search(0) is None  
    
    # DELETE()

    def test_delete_to_empty(self):
        test_tree = RedBlackTree()
        test_tree.insert(0)

        test_tree.delete(0)
        assert test_tree.root is None

    def test_delete_to_one(self):
            test_tree = RedBlackTree()
            _insert_from_key_list(test_tree, [0, 1])
    
            test_tree.delete(0)
            assert test_tree.root.parent is None
            assert not test_tree.root.color
            assert test_tree.root.key == 1
            assert test_tree.root.left is None
            assert test_tree.root.right is None

    def test_delete_many_root(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, nodes)

        test_tree.delete(38)
        nodes = sorted(nodes)
        nodes.remove(38)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

    def test_delete_many_almost_leaf(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, nodes)

        test_tree.delete(8)
        nodes = sorted(nodes)
        nodes.remove(8)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

    def test_delete_many_middle_red(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, nodes)

        test_tree.delete(19)
        nodes = sorted(nodes)
        nodes.remove(19)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

    def test_delete_many_middle_black(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, nodes)

        test_tree.delete(12)
        nodes = sorted(nodes)
        nodes.remove(12)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

    def test_delete_one_from_leaf_and_root(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12, 19, 8]
        _insert_from_key_list(test_tree, nodes)

        test_tree.delete(41)
        nodes = sorted(nodes)
        nodes.remove(41)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

    ### INTEGRATION TESTS
    def test_integration_small(self):
        test_tree = RedBlackTree()
        nodes = [41, 38, 31, 12]
        _insert_from_key_list(test_tree, nodes)

        test_tree.delete(test_tree.search(12).key)
        assert test_tree.traverse() == [31, 38, 41]
        _assert_red_black_properties(test_tree)

        test_tree.insert(33)
        assert test_tree.traverse() == [31, 33, 38, 41]
        _assert_red_black_properties(test_tree)
        
        test_tree.delete(33)
        assert test_tree.traverse() == [31, 38, 41]
        _assert_red_black_properties(test_tree)

        test_tree.insert(6)
        assert test_tree.traverse() == [6, 31, 38, 41]
        _assert_red_black_properties(test_tree)

    ### INTEGRATION TESTS
    def test_integration_large(self):
        test_tree = RedBlackTree()
        nodes = [5, 29, 26, 90, 22, 294, 239, 4923, 6, 283, 47, 48, 293]
        _insert_from_key_list(test_tree, nodes)
        nodes = sorted(nodes)

        test_tree.delete(test_tree.search(26).key)
        nodes.remove(26)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

        test_tree.insert(92)
        nodes.append(92)
        nodes = sorted(nodes)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)

        test_tree.delete(test_tree.search(283).key)
        nodes.remove(283)
        assert test_tree.traverse() == nodes
        _assert_red_black_properties(test_tree)