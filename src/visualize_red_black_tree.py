from .red_black_tree import RedBlackTree
from igraph import Graph, plot
import matplotlib.pyplot as plt

def _insert_from_key_list(tree, key_list):
    for key in key_list:
        tree.insert(key)

def _get_size_labels_colors_edges(tree):
    labels = []
    colors = []
    edges = []
    def _helper(node, parent_index):
        if node is not None:
            index = len(labels)
            labels.append(node.key)
            colors.append("red" if node.color else "black")
            
            if parent_index is not None:
                edges.append([parent_index, index])

            _helper(node.left, index)
            _helper(node.right, index)

    _helper(tree.root, None)
    return len(labels), labels, colors, edges

def visualize(tree):
    size, labels, colors, edges = _get_size_labels_colors_edges(tree)
    vertex_attrs = {"label": labels,
                    "color": colors,
                    "label_color": "white"}

    t = Graph(n=size, edges=edges, vertex_attrs=vertex_attrs)
    if tree.root is not None:
        layout = Graph.layout(t, layout='tree', root=[0]) # set to tree layout with root as first vertex in lists
    else: 
        layout = Graph.layout(t, layout='tree') # handle empty tree (shows blank)
    
    fig, ax = plt.subplots()
    ax.invert_yaxis() # place root at top of graph
    visual_style = {}
    visual_style["vertex_size"] = 50 # Make nodes appear slightly bigger (fits 4 digits)
    plot(t, layout=layout, target=ax, **visual_style)
    plt.show()