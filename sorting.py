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


def radix_sort(arr: List[int]) -> List[int]:
    """
    Radix Sort Algorithm

    A non-comparative sorting algorithm that sorts integers by processing
    individual digits. It uses counting sort as a subroutine to sort digits
    from least significant to most significant (LSD variant).

    Time Complexity: O(d * (n + k)) where d is the number of digits,
                     n is the array size, k is the range of digits (0-9)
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

    # Find the maximum number to determine the number of digits
    max_num = max(result)

    # Process each digit position, starting from least significant
    exp = 1  # Current digit position (1 = ones, 10 = tens, 100 = hundreds, etc.)
    while max_num // exp > 0:
        # Perform counting sort on the current digit
        result = _counting_sort_by_digit(result, exp)
        exp *= 10

    return result


def _counting_sort_by_digit(arr: List[int], exp: int) -> List[int]:
    """
    Helper function for radix sort: performs counting sort on a specific digit.

    This is a stable sorting algorithm that sorts the array based on the digit
    at position 'exp' (ones, tens, hundreds, etc.).

    Args:
        arr: List of integers to sort
        exp: The digit position to sort by (1 for ones, 10 for tens, etc.)

    Returns:
        Array sorted by the specified digit position
    """
    n = len(arr)
    output = [0] * n
    count = [0] * 10  # Digits range from 0 to 9

    # Store count of occurrences of each digit
    for i in range(n):
        digit = (arr[i] // exp) % 10
        count[digit] += 1

    # Change count[i] to contain actual position of this digit in output
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build the output array (iterate backwards to maintain stability)
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    return output


if __name__ == "__main__":
    # Test the algorithms
    test_array = [64, 34, 25, 12, 22, 11, 90]

    print(f"Original array: {test_array}")
    print(f"Bubble sort:    {bubble_sort(test_array)}")
    print(f"Selection sort: {selection_sort(test_array)}")
    print(f"Radix sort:     {radix_sort(test_array)}")

    # Additional test for radix sort with larger numbers
    print("\nRadix sort with larger numbers:")
    large_numbers = [170, 45, 75, 90, 802, 24, 2, 66]
    print(f"Original: {large_numbers}")
    print(f"Sorted:   {radix_sort(large_numbers)}")
