"""
Візуалізація бінарної купи у вигляді дерева.

Модуль містить функції для перетворення бінарної купи (представленої 
у вигляді списку) в бінарне дерево та його візуалізації за допомогою 
NetworkX та Matplotlib.
"""

import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    """Клас для представлення вузла бінарного дерева."""
    def __init__(self, key, color="skyblue"):
        """
        Ініціалізація вузла дерева.
        
        Args:
            key: значення вузла
            color: колір вузла для візуалізації (за замовчуванням "skyblue")
        """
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


def draw_tree(tree_root):
    """
    Візуалізує бінарне дерево.
    
    Args:
        tree_root: корінь дерева
    """
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def heap_to_tree(heap, index=0):
    """
    Перетворює купу (список) на бінарне дерево.
    
    Використовує властивості купи:
    - Для елемента з індексом i:
      * Лівий нащадок: 2*i + 1
      * Правий нащадок: 2*i + 2
    
    Args:
        heap: список елементів купи
        index: індекс поточного елемента (за замовчуванням 0)
        
    Returns:
        Node: корінь побудованого дерева або None, якщо індекс за межами
        
    Часова складність: O(n), де n - кількість елементів у купі
    Просторова складність: O(n)
    """
    if index >= len(heap):
        return None
    
    # Створюємо вузол для поточного елемента
    node = Node(heap[index])
    
    # Індекси лівого та правого нащадків
    left_index = 2 * index + 1
    right_index = 2 * index + 2
    
    # Рекурсивно створюємо ліве та праве піддерево
    node.left = heap_to_tree(heap, left_index)
    node.right = heap_to_tree(heap, right_index)
    
    return node


def visualize_heap(heap):
    """
    Візуалізує бінарну купу у вигляді дерева.
    
    Args:
        heap: список елементів купи
        
    Приклад:
        >>> visualize_heap([0, 1, 3, 4, 5, 10])
        # Відображає мін-купу у вигляді дерева
    """
    if not heap:
        print("Купа порожня")
        return
    
    # Перетворюємо купу на дерево
    root = heap_to_tree(heap)
    
    # Візуалізуємо дерево
    draw_tree(root)


if __name__ == "__main__":
    # Приклад мін-купи
    min_heap = [0, 1, 3, 4, 5, 10]
    
    print("Візуалізація мін-купи:")
    print(f"Купа: {min_heap}")
    visualize_heap(min_heap)
    
    # Приклад макс-купи
    max_heap = [10, 9, 7, 5, 3, 1, 0]
    
    print("\nВізуалізація макс-купи:")
    print(f"Купа: {max_heap}")
    visualize_heap(max_heap)
