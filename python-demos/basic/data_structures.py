"""
GitHub Copilot Demo: Basic Data Structures
==========================================

This module demonstrates basic data structure implementations using GitHub Copilot.
Learn how to prompt Copilot to generate common data structures and algorithms.

Copilot Tips:
- Describe the data structure behavior in comments
- Use standard method names (push, pop, enqueue, dequeue)
- Provide clear class and method documentation
"""

from typing import Any, Optional, List


class SimpleStack:
    """A simple stack implementation using a list.
    
    Stack follows LIFO (Last In, First Out) principle.
    """
    
    def __init__(self):
        """Initialize an empty stack."""
        # TODO: Use GitHub Copilot to initialize the stack
        # Hint: Use a list to store stack elements
        self._items = []
    
    def push(self, item: Any) -> None:
        """Add an item to the top of the stack.
        
        Args:
            item: Item to add to the stack
        """
        # TODO: Use Copilot to implement push operation
        self._items.append(item)
    
    def pop(self) -> Any:
        """Remove and return the top item from the stack.
        
        Returns:
            The top item from the stack
            
        Raises:
            IndexError: If the stack is empty
        """
        # TODO: Use Copilot to implement pop operation with error handling
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()
    
    def peek(self) -> Any:
        """Return the top item without removing it.
        
        Returns:
            The top item from the stack
            
        Raises:
            IndexError: If the stack is empty
        """
        # TODO: Use Copilot to implement peek operation
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Check if the stack is empty.
        
        Returns:
            True if stack is empty, False otherwise
        """
        # TODO: Use Copilot to implement empty check
        return len(self._items) == 0
    
    def size(self) -> int:
        """Get the number of items in the stack.
        
        Returns:
            Number of items in the stack
        """
        # TODO: Use Copilot to implement size method
        return len(self._items)


class SimpleQueue:
    """A simple queue implementation using a list.
    
    Queue follows FIFO (First In, First Out) principle.
    """
    
    def __init__(self):
        """Initialize an empty queue."""
        # TODO: Use GitHub Copilot to initialize the queue
        self._items = []
    
    def enqueue(self, item: Any) -> None:
        """Add an item to the rear of the queue.
        
        Args:
            item: Item to add to the queue
        """
        # TODO: Use Copilot to implement enqueue operation
        self._items.append(item)
    
    def dequeue(self) -> Any:
        """Remove and return the front item from the queue.
        
        Returns:
            The front item from the queue
            
        Raises:
            IndexError: If the queue is empty
        """
        # TODO: Use Copilot to implement dequeue operation
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)
    
    def front(self) -> Any:
        """Return the front item without removing it.
        
        Returns:
            The front item from the queue
            
        Raises:
            IndexError: If the queue is empty
        """
        # TODO: Use Copilot to implement front operation
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self._items[0]
    
    def is_empty(self) -> bool:
        """Check if the queue is empty.
        
        Returns:
            True if queue is empty, False otherwise
        """
        # TODO: Use Copilot to implement empty check
        return len(self._items) == 0
    
    def size(self) -> int:
        """Get the number of items in the queue.
        
        Returns:
            Number of items in the queue
        """
        # TODO: Use Copilot to implement size method
        return len(self._items)


class SimpleLinkedList:
    """A simple singly linked list implementation."""
    
    class Node:
        """A node in the linked list."""
        
        def __init__(self, data: Any, next_node: Optional['SimpleLinkedList.Node'] = None):
            """Initialize a node.
            
            Args:
                data: Data to store in the node
                next_node: Reference to the next node
            """
            # TODO: Use Copilot to initialize node data and next pointer
            self.data = data
            self.next = next_node
    
    def __init__(self):
        """Initialize an empty linked list."""
        # TODO: Use Copilot to initialize the linked list
        self.head = None
        self._size = 0
    
    def append(self, data: Any) -> None:
        """Add a new node at the end of the list.
        
        Args:
            data: Data to add to the list
        """
        # TODO: Use Copilot to implement append operation
        new_node = self.Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1
    
    def prepend(self, data: Any) -> None:
        """Add a new node at the beginning of the list.
        
        Args:
            data: Data to add to the list
        """
        # TODO: Use Copilot to implement prepend operation
        new_node = self.Node(data, self.head)
        self.head = new_node
        self._size += 1
    
    def remove(self, data: Any) -> bool:
        """Remove the first occurrence of data from the list.
        
        Args:
            data: Data to remove
            
        Returns:
            True if data was found and removed, False otherwise
        """
        # TODO: Use Copilot to implement remove operation
        if self.head is None:
            return False
        
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True
        
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        
        return False
    
    def find(self, data: Any) -> bool:
        """Check if data exists in the list.
        
        Args:
            data: Data to search for
            
        Returns:
            True if data is found, False otherwise
        """
        # TODO: Use Copilot to implement find operation
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    
    def size(self) -> int:
        """Get the number of nodes in the list.
        
        Returns:
            Number of nodes in the list
        """
        # TODO: Use Copilot to implement size method
        return self._size
    
    def to_list(self) -> List[Any]:
        """Convert the linked list to a Python list.
        
        Returns:
            List containing all elements from the linked list
        """
        # TODO: Use Copilot to convert linked list to Python list
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result


def binary_search(arr: List[int], target: int) -> int:
    """Perform binary search on a sorted array.
    
    Args:
        arr: Sorted array to search in
        target: Value to search for
        
    Returns:
        Index of target if found, -1 otherwise
        
    Example:
        >>> binary_search([1, 3, 5, 7, 9], 5)
        2
    """
    # TODO: Use GitHub Copilot to implement binary search algorithm
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def bubble_sort(arr: List[int]) -> List[int]:
    """Sort an array using bubble sort algorithm.
    
    Args:
        arr: Array to sort
        
    Returns:
        New sorted array
        
    Example:
        >>> bubble_sort([64, 34, 25, 12, 22, 11, 90])
        [11, 12, 22, 25, 34, 64, 90]
    """
    # TODO: Use Copilot to implement bubble sort algorithm
    arr_copy = arr.copy()
    n = len(arr_copy)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
    
    return arr_copy


if __name__ == "__main__":
    # Demo the data structures
    print("=== GitHub Copilot Data Structures Demo ===")
    
    # Stack demo
    print("\n--- Stack Demo ---")
    stack = SimpleStack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"Stack size: {stack.size()}")
    print(f"Top element: {stack.peek()}")
    print(f"Popped: {stack.pop()}")
    print(f"Stack size after pop: {stack.size()}")
    
    # Queue demo
    print("\n--- Queue Demo ---")
    queue = SimpleQueue()
    queue.enqueue("first")
    queue.enqueue("second")
    queue.enqueue("third")
    print(f"Queue size: {queue.size()}")
    print(f"Front element: {queue.front()}")
    print(f"Dequeued: {queue.dequeue()}")
    print(f"Queue size after dequeue: {queue.size()}")
    
    # Linked List demo
    print("\n--- Linked List Demo ---")
    linked_list = SimpleLinkedList()
    linked_list.append(1)
    linked_list.append(2)
    linked_list.prepend(0)
    print(f"List contents: {linked_list.to_list()}")
    print(f"Find 2: {linked_list.find(2)}")
    print(f"Remove 1: {linked_list.remove(1)}")
    print(f"List after removal: {linked_list.to_list()}")
    
    # Algorithm demos
    print("\n--- Algorithm Demos ---")
    sorted_array = [1, 3, 5, 7, 9, 11, 13]
    target = 7
    result = binary_search(sorted_array, target)
    print(f"Binary search for {target} in {sorted_array}: index {result}")
    
    unsorted_array = [64, 34, 25, 12, 22, 11, 90]
    sorted_result = bubble_sort(unsorted_array)
    print(f"Bubble sort of {unsorted_array}: {sorted_result}")