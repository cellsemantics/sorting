"""
Sorting Algorithms Collection

A collection of classic sorting algorithms for educational purposes.
Each algorithm includes type hints and docstrings.
"""
from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
    """
    Bubble Sort Algorithm

    Repeatedly steps through the list, compares adjacent elements,
    and swaps them if they are in the wrong order.

    Time Complexity: O(n^2)
    Space Complexity: O(1)

    Args:
        arr: List of integers to sort

    Returns:
        Sorted list in ascending order
    """
    n = len(arr)
    result = arr.copy()  # Don't modify original

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        # If no swapping occurred, array is already sorted
        if not swapped:
            break

    return result


def selection_sort(arr: List[int]) -> List[int]:
    """
    Selection Sort Algorithm

    Divides the input into a sorted and unsorted region,
    repeatedly selects the smallest element from unsorted region.

    Time Complexity: O(n^2)
    Space Complexity: O(1)

    Args:
        arr: List of integers to sort

    Returns:
        Sorted list in ascending order
    """
    n = len(arr)
    result = arr.copy()

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]

    return result


if __name__ == "__main__":
    # Test the algorithms
    test_array = [64, 34, 25, 12, 22, 11, 90]

    print(f"Original array: {test_array}")
    print(f"Bubble sort:    {bubble_sort(test_array)}")
    print(f"Selection sort: {selection_sort(test_array)}")
