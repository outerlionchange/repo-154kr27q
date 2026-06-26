"""Tests for data_structures module."""

import pytest

from src.data_structures import Stack, Queue, LinkedList, BinarySearchTree


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.size() == 1

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push("a")
        s.push("b")
        assert s.size() == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty() is True
        assert s.size() == 0

    def test_repr(self):
        s = Stack()
        s.push(1)
        assert repr(s) == "Stack([1])"

    def test_contains(self):
        s = Stack()
        s.push(10)
        s.push(20)
        assert 10 in s
        assert 30 not in s


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        q.enqueue("c")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"
        assert q.dequeue() == "c"

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.front() == 1
        assert q.size() == 2

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.clear()
        assert q.is_empty() is True

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        assert repr(q) == "Queue([1])"

    def test_contains(self):
        q = Queue()
        q.enqueue(5)
        assert 5 in q
        assert 99 not in q


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert ll.to_list() == [3, 2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.delete(1)
        assert ll.to_list() == [2]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(3)
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(ValueError, match="not found"):
            ll.delete(99)

    def test_delete_from_empty(self):
        ll = LinkedList()
        with pytest.raises(ValueError, match="not found"):
            ll.delete(1)

    def test_find(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.find(10) is True
        assert ll.find(99) is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2
        ll.delete(1)
        assert ll.size() == 1

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"

    def test_contains(self):
        ll = LinkedList()
        ll.append(5)
        assert 5 in ll
        assert 99 not in ll

    def test_len(self):
        ll = LinkedList()
        assert len(ll) == 0
        ll.append(1)
        assert len(ll) == 1


class TestBinarySearchTree:
    def test_insert_and_search(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        assert bst.search(5) is True
        assert bst.search(3) is True
        assert bst.search(7) is True
        assert bst.search(99) is False

    def test_insert_duplicate(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(5)
        assert bst.size() == 1

    def test_inorder(self):
        bst = BinarySearchTree()
        for val in [5, 3, 7, 1, 4, 6, 8]:
            bst.insert(val)
        assert bst.inorder() == [1, 3, 4, 5, 6, 7, 8]

    def test_min_value(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        assert bst.min_value() == 3

    def test_min_value_empty(self):
        bst = BinarySearchTree()
        with pytest.raises(ValueError, match="empty"):
            bst.min_value()

    def test_max_value(self):
        bst = BinarySearchTree()
        bst.insert(5)
        bst.insert(3)
        bst.insert(7)
        assert bst.max_value() == 7

    def test_max_value_empty(self):
        bst = BinarySearchTree()
        with pytest.raises(ValueError, match="empty"):
            bst.max_value()

    def test_height(self):
        bst = BinarySearchTree()
        assert bst.height() == -1
        bst.insert(5)
        assert bst.height() == 0
        bst.insert(3)
        bst.insert(7)
        assert bst.height() == 1

    def test_size(self):
        bst = BinarySearchTree()
        assert bst.size() == 0
        bst.insert(5)
        bst.insert(3)
        assert bst.size() == 2

    def test_is_empty(self):
        bst = BinarySearchTree()
        assert bst.is_empty() is True
        bst.insert(1)
        assert bst.is_empty() is False

    def test_contains(self):
        bst = BinarySearchTree()
        bst.insert(10)
        assert 10 in bst
        assert 99 not in bst

    def test_len(self):
        bst = BinarySearchTree()
        assert len(bst) == 0
        bst.insert(1)
        bst.insert(2)
        assert len(bst) == 2

    def test_search_empty_tree(self):
        bst = BinarySearchTree()
        assert bst.search(1) is False

    def test_inorder_empty(self):
        bst = BinarySearchTree()
        assert bst.inorder() == []
