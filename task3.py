import heapq


def dijkstra(graph, start):
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів у зваженому графі.
    
    Використовує бінарну купу (heapq) для оптимізації вибору вершин.
    
    Args:
        graph: словник {вершина: [(сусід, вага), ...]}
        start: початкова вершина
        
    Returns:
        dict: відстані від початкової вершини до всіх інших
        
    Часова складність: O((V + E) log V)
    Просторова складність: O(V)
    """
    # Ініціалізація відстаней
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    
    # Мін-купа: (відстань, вершина)
    heap = [(0, start)]
    visited = set()
    
    while heap:
        current_distance, current_vertex = heapq.heappop(heap)
        
        # Якщо вершина вже оброблена, пропускаємо
        if current_vertex in visited:
            continue
            
        visited.add(current_vertex)
        
        # Оновлюємо відстані до сусідів
        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight
            
            # Якщо знайшли коротший шлях
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(heap, (distance, neighbor))
    
    return distances


def dijkstra_with_path(graph, start):
    """
    Алгоритм Дейкстри з відновленням шляхів.
    
    Args:
        graph: словник {вершина: [(сусід, вага), ...]}
        start: початкова вершина
        
    Returns:
        tuple: (відстані, попередники для побудови шляхів)
    """
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    previous = {vertex: None for vertex in graph}
    
    heap = [(0, start)]
    visited = set()
    
    while heap:
        current_distance, current_vertex = heapq.heappop(heap)
        
        if current_vertex in visited:
            continue
            
        visited.add(current_vertex)
        
        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(heap, (distance, neighbor))
    
    return distances, previous


def get_path(previous, start, end):
    """
    Відновлює шлях від початкової до кінцевої вершини.
    
    Args:
        previous: словник попередників
        start: початкова вершина
        end: кінцева вершина
        
    Returns:
        list: шлях від start до end
    """
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    
    if path[0] == start:
        return path
    else:
        return []  # Шлях не існує


# Тестування
if __name__ == "__main__":
    # Приклад графа
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('A', 1), ('C', 2), ('D', 5)],
        'C': [('A', 4), ('B', 2), ('D', 1)],
        'D': [('B', 5), ('C', 1), ('E', 3)],
        'E': [('D', 3)]
    }
    
    start_vertex = 'A'
    
    # Знаходимо найкоротші відстані
    distances = dijkstra(graph, start_vertex)
    
    print(f"Найкоротші відстані від вершини {start_vertex}:")
    for vertex, distance in sorted(distances.items()):
        print(f"  {start_vertex} -> {vertex}: {distance}")
    
    # Знаходимо відстані та шляхи
    print(f"\nНайкоротші шляхи від вершини {start_vertex}:")
    distances, previous = dijkstra_with_path(graph, start_vertex)
    
    for vertex in sorted(graph.keys()):
        if vertex != start_vertex:
            path = get_path(previous, start_vertex, vertex)
            if path:
                path_str = ' -> '.join(path)
                print(f"  {path_str} (відстань: {distances[vertex]})")
            else:
                print(f"  Шлях до {vertex} не існує")