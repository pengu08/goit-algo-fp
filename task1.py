class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        if not self.head:
            self.head = Node(data)
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = Node(data)

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def reverse(self):
        """Реверсування списку"""
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def insertion_sort(self):
        """Сортування вставками"""
        if not self.head or not self.head.next:
            return
        
        sorted_head = None
        current = self.head
        
        while current:
            next_node = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
        
        self.head = sorted_head

    def _sorted_insert(self, sorted_head, node):
        """Вставка вузла у відсортований список"""
        if not sorted_head or sorted_head.data >= node.data:
            node.next = sorted_head
            return node
        
        current = sorted_head
        while current.next and current.next.data < node.data:
            current = current.next
        
        node.next = current.next
        current.next = node
        return sorted_head

def merge_sorted_lists(list1, list2):
    """Об'єднання двох відсортованих списків"""
    dummy = Node(0)
    tail = dummy
    
    head1 = list1.head
    head2 = list2.head
    
    while head1 and head2:
        if head1.data <= head2.data:
            tail.next = head1
            head1 = head1.next
        else:
            tail.next = head2
            head2 = head2.next
        tail = tail.next
    
    tail.next = head1 if head1 else head2
    
    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

# Тестування
if __name__ == "__main__":
    # Реверсування
    print("Реверсування:")
    ll = LinkedList()
    for i in [1, 2, 3, 4, 5]:
        ll.append(i)
    print("Оригінальний список:")
    ll.print_list()
    ll.reverse()
    print("Реверсований список:")
    ll.print_list()

    # Сортування
    print("\nСортування:")
    ll2 = LinkedList()
    for i in [5, 2, 8, 1, 9]:
        ll2.append(i)
    print("До сортування:")
    ll2.print_list()
    ll2.insertion_sort()
    print("Після сортування:")
    ll2.print_list()

    # Об'єднання
    print("\nОб'єднання відсортованих списків:")
    ll3 = LinkedList()
    ll4 = LinkedList()
    for i in [1, 3, 5]:
        ll3.append(i)
    for i in [2, 4, 6]:
        ll4.append(i)
    print("Список 1:")
    ll3.print_list()
    print("Список 2:")
    ll4.print_list()
    merged = merge_sorted_lists(ll3, ll4)
    print("Об'єднаний список:")
    merged.print_list()
