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


def bucket_sort(arr: List[int]) -> List[int]:
    """
    Bucket Sort Algorithm

    Distributes elements into buckets based on their value range,
    sorts individual buckets, then concatenates them to produce the final sorted array.
    Works well when input is uniformly distributed over a range.

    Time Complexity: O(n + k) average, O(n²) worst
    Space Complexity: O(n + k)

    Args:
        arr: List of integers to sort

    Returns:
        Sorted list in ascending order
    """
    # Handle edge cases
    if len(arr) <= 1:
        return arr.copy()
    
    result = arr.copy()
    
    # Find the range of values
    min_val = min(result)
    max_val = max(result)
    
    # Determine number of buckets (using square root heuristic)
    # Ensure at least 1 bucket
    bucket_count = max(1, len(result) // 2) if len(result) > 1 else 1
    
    # Create empty buckets
    buckets = [[] for _ in range(bucket_count)]
    
    # Calculate bucket range
    value_range = max_val - min_val
    
    # Distribute elements into buckets
    if value_range == 0:
        # All elements are the same
        return result
    
    for num in result:
        # Calculate which bucket this element belongs to
        # Map value to bucket index: (num - min_val) / value_range * (bucket_count - 1)
        bucket_index = int((num - min_val) / value_range * (bucket_count - 1))
        # Ensure index is within bounds
        bucket_index = min(bucket_index, bucket_count - 1)
        buckets[bucket_index].append(num)
    
    # Sort individual buckets and concatenate results
    sorted_result = []
    for bucket in buckets:
        if bucket:
            # Use insertion sort for each bucket (educational approach)
            # Could also use built-in sorted() for efficiency
            sorted_bucket = _insertion_sort(bucket)
            sorted_result.extend(sorted_bucket)
    
    return sorted_result


def _insertion_sort(arr: List[int]) -> List[int]:
    """
    Helper function: Insertion Sort for bucket sort

    Sorts a small list using insertion sort algorithm.
    Used internally by bucket_sort to sort individual buckets.

    Args:
        arr: List of integers to sort

    Returns:
        Sorted list in ascending order
    """
    if len(arr) <= 1:
        return arr
    
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        # Move elements greater than key one position ahead
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    
    return result


if __name__ == "__main__":
    # Test the algorithms
    test_array = [64, 34, 25, 12, 22, 11, 90]

    print(f"Original array: {test_array}")
    print(f"Bubble sort:    {bubble_sort(test_array)}")
    print(f"Selection sort: {selection_sort(test_array)}")
    
    # Test bucket sort with specified example
    bucket_test = [29, 25, 3, 49, 9, 37, 21, 43]
    print(f"\nBucket sort test:")
    print(f"Original array: {bucket_test}")
    print(f"Bucket sort:    {bucket_sort(bucket_test)}")
