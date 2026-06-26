"""Custom data structure implementations."""


class Stack:
    """A LIFO stack implementation."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        """Return True if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self):
        """Remove all items from the stack."""
        self._items.clear()

    def __repr__(self):
        return f"Stack({self._items})"

    def __contains__(self, item):
        return item in self._items


class Queue:
    """A FIFO queue implementation."""

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self):
        """Return the front item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self):
        """Return True if the queue is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self):
        """Remove all items from the queue."""
        self._items.clear()

    def __repr__(self):
        return f"Queue({self._items})"

    def __contains__(self, item):
        return item in self._items


class LinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list implementation."""

    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, data):
        """Add an element to the end of the list."""
        new_node = LinkedListNode(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data):
        """Add an element to the beginning of the list."""
        new_node = LinkedListNode(data, self.head)
        self.head = new_node
        self._size += 1

    def delete(self, data):
        """Delete the first occurrence of data. Raises ValueError if not found."""
        if self.head is None:
            raise ValueError(f"{data} not found in list")
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next
        raise ValueError(f"{data} not found in list")

    def find(self, data):
        """Return True if data is in the list."""
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self):
        """Convert the linked list to a Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def size(self):
        """Return the number of elements in the list."""
        return self._size

    def is_empty(self):
        """Return True if the list is empty."""
        return self._size == 0

    def reverse(self):
        """Reverse the linked list in place."""
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def __repr__(self):
        return f"LinkedList({self.to_list()})"

    def __contains__(self, data):
        return self.find(data)

    def __len__(self):
        return self._size


class BinarySearchTree:
    """A binary search tree implementation."""

    class Node:
        def __init__(self, value):
            self.value = value
            self.left = None
            self.right = None

    def __init__(self):
        self.root = None
        self._size = 0

    def insert(self, value):
        """Insert a value into the BST."""
        if self.root is None:
            self.root = self.Node(value)
            self._size += 1
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = self.Node(value)
                self._size += 1
            else:
                self._insert_recursive(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = self.Node(value)
                self._size += 1
            else:
                self._insert_recursive(node.right, value)

    def search(self, value):
        """Return True if value exists in the BST."""
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        if value < node.value:
            return self._search_recursive(node.left, value)
        return self._search_recursive(node.right, value)

    def inorder(self):
        """Return an inorder traversal of the BST as a list."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

    def min_value(self):
        """Return the minimum value in the BST."""
        if self.root is None:
            raise ValueError("Tree is empty")
        current = self.root
        while current.left:
            current = current.left
        return current.value

    def max_value(self):
        """Return the maximum value in the BST."""
        if self.root is None:
            raise ValueError("Tree is empty")
        current = self.root
        while current.right:
            current = current.right
        return current.value

    def height(self):
        """Return the height of the BST."""
        return self._height_recursive(self.root)

    def _height_recursive(self, node):
        if node is None:
            return -1
        return 1 + max(
            self._height_recursive(node.left),
            self._height_recursive(node.right)
        )

    def size(self):
        """Return the number of nodes in the BST."""
        return self._size

    def is_empty(self):
        """Return True if the BST is empty."""
        return self._size == 0

    def __contains__(self, value):
        return self.search(value)

    def __len__(self):
        return self._size
