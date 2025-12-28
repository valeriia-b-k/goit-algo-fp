import uuid
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph


def gradient_colors(n, start_hex="#0B2A6F", end_hex="#BFDFFF"):
    def hex_to_rgb(h):
        h = h.lstrip("#")
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

    def rgb_to_hex(r, g, b):
        return f"#{r:02X}{g:02X}{b:02X}"

    sr, sg, sb = hex_to_rgb(start_hex)
    er, eg, eb = hex_to_rgb(end_hex)

    if n <= 1:
        return [start_hex]

    colors = []
    for i in range(n):
        t = i / (n - 1)
        r = int(sr + (er - sr) * t)
        g = int(sg + (eg - sg) * t)
        b = int(sb + (eb - sb) * t)
        colors.append(rgb_to_hex(r, g, b))
    return colors


def collect_nodes_bfs(root):
    if root is None:
        return []
    q = deque([root])
    res = []
    seen = set()
    while q:
        node = q.popleft()
        if node.id in seen:
            continue
        seen.add(node.id)
        res.append(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return res


def draw_tree_in_axes(ax, tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    ax.clear()
    if title:
        ax.set_title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2500, node_color=colors, ax=ax)
    ax.axis("off")


def reset_colors(root, default="skyblue"):
    for node in collect_nodes_bfs(root):
        node.color = default


def visualize_dfs_one_window(root, pause=0.7):
    all_nodes = collect_nodes_bfs(root)
    colors = gradient_colors(len(all_nodes))

    reset_colors(root)

    fig, ax = plt.subplots(figsize=(10, 6))
    plt.ion() 

    stack = [root]
    visited = set()
    step = 0

    while stack:
        node = stack.pop()
        if node.id in visited:
            continue
        visited.add(node.id)

        node.color = colors[step]
        step += 1

        draw_tree_in_axes(ax, root, title=f"DFS (стек) — крок {step}: відвідали {node.val}")
        plt.pause(pause)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    plt.ioff()
    plt.show()


def visualize_bfs_one_window(root, pause=0.7):
    all_nodes = collect_nodes_bfs(root)
    colors = gradient_colors(len(all_nodes))

    reset_colors(root)

    fig, ax = plt.subplots(figsize=(10, 6))
    plt.ion()

    q = deque([root])
    visited = set()
    step = 0

    while q:
        node = q.popleft()
        if node.id in visited:
            continue
        visited.add(node.id)

        node.color = colors[step]
        step += 1

        draw_tree_in_axes(ax, root, title=f"BFS (черга) — крок {step}: відвідали {node.val}")
        plt.pause(pause)

        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

    plt.ioff()
    plt.show()


root = Node(0)
root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)
root.right = Node(1)
root.right.left = Node(3)


visualize_dfs_one_window(root, pause=0.9)
visualize_bfs_one_window(root, pause=0.9)
