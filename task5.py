"""
Візуалізація обходу бінарного дерева в глибину (DFS) та в ширину (BFS).

Модуль демонструє обходи дерева з візуалізацією кожного кроку,
використовуючи різні кольори для вузлів від темних до світлих відтінків.
"""

import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    """Клас для представлення вузла бінарного дерева."""
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає вузли та ребра до графа.
    
    Args:
        graph: граф NetworkX
        node: поточний вузол дерева
        pos: словник позицій вузлів
        x: горизонтальна координата
        y: вертикальна координата
        layer: рівень дерева (глибина)
        
    Returns:
        graph: оновлений граф
    """
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Binary Tree"):
    """
    Візуалізує бінарне дерево.
    
    Args:
        tree_root: корінь дерева
        title: заголовок графіка
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=2500, node_color=colors, edge_color='gray')
    plt.title(title)
    plt.show()


def generate_color(step, total_steps):
    """
    Генерує колір від темного до світлого відтінку синього.
    
    Args:
        step: поточний крок обходу (0-based)
        total_steps: загальна кількість кроків
        
    Returns:
        str: колір у форматі #RRGGBB
    """
    # Інтенсивність від 20 (темний) до 255 (світлий)
    intensity = int(20 + (235 * step / max(total_steps - 1, 1)))
    return f"#{intensity:02x}{intensity//2:02x}{min(255, intensity + 50):02x}"


def dfs_traversal(root):
    """
    Обхід дерева в глибину (DFS) з використанням стека.
    
    Args:
        root: корінь дерева
        
    Returns:
        list: список вузлів у порядку обходу
    """
    if not root:
        return []
    
    visited = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        visited.append(node)
        
        # Додаємо праву, потім ліву (щоб ліва оброблялась першою)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return visited


def bfs_traversal(root):
    """
    Обхід дерева в ширину (BFS) з використанням черги.
    
    Args:
        root: корінь дерева
        
    Returns:
        list: список вузлів у порядку обходу
    """
    if not root:
        return []
    
    visited = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        visited.append(node)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return visited


def visualize_traversal(root, traversal_type="DFS"):
    """
    Візуалізує обхід дерева з кольоровим кодуванням вузлів.
    
    Args:
        root: корінь дерева
        traversal_type: тип обходу ("DFS" або "BFS")
    """
    # Виконуємо обхід
    if traversal_type == "DFS":
        visited = dfs_traversal(root)
        title = "Обхід в глибину (DFS)"
    else:
        visited = bfs_traversal(root)
        title = "Обхід в ширину (BFS)"
    
    # Присвоюємо кольори вузлам
    total_steps = len(visited)
    for step, node in enumerate(visited):
        node.color = generate_color(step, total_steps)
    
    # Візуалізуємо
    draw_tree(root, title)
    
    # Виводимо порядок обходу
    print(f"\n{title}:")
    print("Порядок відвідування:", " -> ".join(str(node.val) for node in visited))


if __name__ == "__main__":
    # Створення дерева
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    root.right.right = Node(7)
    
    # Візуалізація DFS
    visualize_traversal(root, "DFS")
    
    # Відновлюємо початкові кольори для другого обходу
    def reset_colors(node):
        if node:
            node.color = "#1296F0"
            reset_colors(node.left)
            reset_colors(node.right)
    
    reset_colors(root)
    
    # Візуалізація BFS
    visualize_traversal(root, "BFS")
