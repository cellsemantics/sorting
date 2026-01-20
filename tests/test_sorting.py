"""
Unit tests for sorting algorithms
"""
import pytest
import sys
sys.path.insert(0, '..')

from sorting import bubble_sort, selection_sort, radix_sort


class TestBubbleSort:
    """Tests for bubble_sort function"""

    def test_basic_sorting(self):
        assert bubble_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]

    def test_empty_list(self):
        assert bubble_sort([]) == []

    def test_single_element(self):
        assert bubble_sort([42]) == [42]

    def test_already_sorted(self):
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_duplicates(self):
        assert bubble_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == [1, 1, 2, 3, 4, 5, 5, 6, 9]

    def test_negative_numbers(self):
        assert bubble_sort([-5, -1, -3, -2, -4]) == [-5, -4, -3, -2, -1]

    def test_non_mutating(self):
        original = [3, 1, 2]
        bubble_sort(original)
        assert original == [3, 1, 2], "Original list should not be modified"


class TestSelectionSort:
    """Tests for selection_sort function"""

    def test_basic_sorting(self):
        assert selection_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]

    def test_empty_list(self):
        assert selection_sort([]) == []

    def test_single_element(self):
        assert selection_sort([42]) == [42]

    def test_already_sorted(self):
        assert selection_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_duplicates(self):
        assert selection_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == [1, 1, 2, 3, 4, 5, 5, 6, 9]

    def test_non_mutating(self):
        original = [3, 1, 2]
        selection_sort(original)
        assert original == [3, 1, 2], "Original list should not be modified"


class TestRadixSort:
    """Tests for radix_sort function"""

    def test_basic_sorting(self):
        assert radix_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]

    def test_empty_list(self):
        assert radix_sort([]) == []

    def test_single_element(self):
        assert radix_sort([42]) == [42]

    def test_already_sorted(self):
        assert radix_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_reverse_sorted(self):
        assert radix_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_duplicates(self):
        assert radix_sort([3, 1, 4, 1, 5, 9, 2, 6, 5]) == [1, 1, 2, 3, 4, 5, 5, 6, 9]

    def test_large_numbers(self):
        assert radix_sort([170, 45, 75, 90, 802, 24, 2, 66]) == [2, 24, 45, 66, 75, 90, 170, 802]

    def test_non_mutating(self):
        original = [3, 1, 2]
        radix_sort(original)
        assert original == [3, 1, 2], "Original list should not be modified"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
