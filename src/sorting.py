"""Sorting algorithm implementations."""


def bubble_sort(arr):
    """Sort a list using bubble sort algorithm. Returns a new sorted list."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    result = arr.copy()
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(arr):
    """Sort a list using selection sort algorithm. Returns a new sorted list."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    result = arr.copy()
    n = len(result)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]
    return result


def insertion_sort(arr):
    """Sort a list using insertion sort algorithm. Returns a new sorted list."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(arr):
    """Sort a list using merge sort algorithm. Returns a new sorted list."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    if len(arr) <= 1:
        return arr.copy()
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left, right):
    """Merge two sorted lists into one sorted list."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr):
    """Sort a list using quick sort algorithm. Returns a new sorted list."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    if len(arr) <= 1:
        return arr.copy()
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def binary_search(arr, target):
    """Search for target in a sorted list. Returns index or -1 if not found."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def counting_sort(arr):
    """Sort a list of non-negative integers using counting sort. Returns a new sorted list."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    if not arr:
        return []
    if any(not isinstance(x, int) or x < 0 for x in arr):
        raise ValueError("Counting sort requires non-negative integers")
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for val in arr:
        count[val] += 1
    result = []
    for val, cnt in enumerate(count):
        result.extend([val] * cnt)
    return result


def is_sorted(arr, reverse=False):
    """Check if a list is sorted."""
    if not isinstance(arr, list):
        raise TypeError("Expected a list")
    if len(arr) <= 1:
        return True
    if reverse:
        return all(arr[i] >= arr[i + 1] for i in range(len(arr) - 1))
    return all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))
