"""Tests for sorting module."""

import pytest

from src.sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    binary_search,
    counting_sort,
    is_sorted,
)


class TestBubbleSort:
    def test_sorted(self):
        assert bubble_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_empty(self):
        assert bubble_sort([]) == []

    def test_single(self):
        assert bubble_sort([1]) == [1]

    def test_already_sorted(self):
        assert bubble_sort([1, 2, 3]) == [1, 2, 3]

    def test_reverse_sorted(self):
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_does_not_mutate(self):
        original = [3, 1, 2]
        bubble_sort(original)
        assert original == [3, 1, 2]

    def test_type_error(self):
        with pytest.raises(TypeError):
            bubble_sort("not a list")


class TestSelectionSort:
    def test_sorted(self):
        assert selection_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_empty(self):
        assert selection_sort([]) == []

    def test_single(self):
        assert selection_sort([1]) == [1]

    def test_negative_numbers(self):
        assert selection_sort([-3, -1, -4]) == [-4, -3, -1]

    def test_does_not_mutate(self):
        original = [3, 1, 2]
        selection_sort(original)
        assert original == [3, 1, 2]

    def test_type_error(self):
        with pytest.raises(TypeError):
            selection_sort(42)


class TestInsertionSort:
    def test_sorted(self):
        assert insertion_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_empty(self):
        assert insertion_sort([]) == []

    def test_single(self):
        assert insertion_sort([1]) == [1]

    def test_duplicates(self):
        assert insertion_sort([2, 2, 2, 1]) == [1, 2, 2, 2]

    def test_does_not_mutate(self):
        original = [3, 1, 2]
        insertion_sort(original)
        assert original == [3, 1, 2]

    def test_type_error(self):
        with pytest.raises(TypeError):
            insertion_sort(42)


class TestMergeSort:
    def test_sorted(self):
        assert merge_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_empty(self):
        assert merge_sort([]) == []

    def test_single(self):
        assert merge_sort([1]) == [1]

    def test_large_list(self):
        import random
        data = list(range(100))
        random.shuffle(data)
        assert merge_sort(data) == sorted(data)

    def test_does_not_mutate(self):
        original = [3, 1, 2]
        merge_sort(original)
        assert original == [3, 1, 2]

    def test_type_error(self):
        with pytest.raises(TypeError):
            merge_sort("string")


class TestQuickSort:
    def test_sorted(self):
        assert quick_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]

    def test_empty(self):
        assert quick_sort([]) == []

    def test_single(self):
        assert quick_sort([1]) == [1]

    def test_all_same(self):
        assert quick_sort([5, 5, 5]) == [5, 5, 5]

    def test_does_not_mutate(self):
        original = [3, 1, 2]
        quick_sort(original)
        assert original == [3, 1, 2]

    def test_type_error(self):
        with pytest.raises(TypeError):
            quick_sort(42)


class TestBinarySearch:
    def test_found(self):
        assert binary_search([1, 3, 5, 7, 9], 5) == 2

    def test_not_found(self):
        assert binary_search([1, 3, 5, 7, 9], 4) == -1

    def test_first_element(self):
        assert binary_search([1, 3, 5], 1) == 0

    def test_last_element(self):
        assert binary_search([1, 3, 5], 5) == 2

    def test_empty_list(self):
        assert binary_search([], 1) == -1

    def test_single_element_found(self):
        assert binary_search([5], 5) == 0

    def test_single_element_not_found(self):
        assert binary_search([5], 3) == -1

    def test_type_error(self):
        with pytest.raises(TypeError):
            binary_search("not a list", 1)


class TestCountingSort:
    def test_sorted(self):
        assert counting_sort([3, 1, 4, 1, 5, 0]) == [0, 1, 1, 3, 4, 5]

    def test_empty(self):
        assert counting_sort([]) == []

    def test_single(self):
        assert counting_sort([1]) == [1]

    def test_all_zeros(self):
        assert counting_sort([0, 0, 0]) == [0, 0, 0]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            counting_sort([-1, 2, 3])

    def test_type_error(self):
        with pytest.raises(TypeError):
            counting_sort("not a list")


class TestIsSorted:
    def test_sorted_ascending(self):
        assert is_sorted([1, 2, 3, 4]) is True

    def test_sorted_descending(self):
        assert is_sorted([4, 3, 2, 1], reverse=True) is True

    def test_unsorted(self):
        assert is_sorted([3, 1, 2]) is False

    def test_empty(self):
        assert is_sorted([]) is True

    def test_single(self):
        assert is_sorted([1]) is True

    def test_with_duplicates(self):
        assert is_sorted([1, 1, 2, 2]) is True

    def test_descending_not_reverse(self):
        assert is_sorted([3, 2, 1]) is False

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_sorted("not a list")
