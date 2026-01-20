# Sorting Algorithm Repository - Liaison Document

## Purpose
This repository contains educational implementations of classic sorting algorithms in Python.
The goal is to provide clear, well-documented code for learning and reference.

## Repository Structure

```
repo/
├── sorting.py          # Main file containing all sorting algorithms
├── tests/
│   └── test_sorting.py # Unit tests for sorting algorithms
└── liaison.md          # This file - context for AI agents
```

## Current Algorithms

| Algorithm | File | Function | Time Complexity | Space Complexity |
|-----------|------|----------|-----------------|------------------|
| Bubble Sort | sorting.py | `bubble_sort()` | O(n²) | O(1) |
| Selection Sort | sorting.py | `selection_sort()` | O(n²) | O(1) |
| Bucket Sort | sorting.py | `bucket_sort()` | O(n + k) average, O(n²) worst | O(n + k) |

## Coding Standards

### Required for all algorithms:
1. **Type hints**: All functions must have proper type annotations
2. **Docstrings**: Google-style docstrings with:
   - Brief description
   - Time/Space complexity
   - Args section
   - Returns section
3. **Non-mutating**: Functions should return a new list, not modify input
4. **Consistent naming**: Use `snake_case` for function names

### Example Template:
```python
def algorithm_name(arr: List[int]) -> List[int]:
    """
    Algorithm Name

    Brief description of the algorithm.

    Time Complexity: O(?)
    Space Complexity: O(?)

    Args:
        arr: List of integers to sort

    Returns:
        Sorted list in ascending order
    """
    result = arr.copy()
    # Implementation
    return result
```

## Algorithms to Add (Roadmap)

Priority order for new algorithms:
1. **Quick Sort** - Divide and conquer, O(n log n) average
2. **Merge Sort** - Stable, O(n log n) guaranteed
3. **Insertion Sort** - Efficient for small/nearly sorted data
4. **Heap Sort** - In-place, O(n log n) guaranteed

## Operations Guide

### Adding a New Algorithm
1. Add the function to `sorting.py`
2. Follow the coding standards above
3. Add a test case in the `if __name__ == "__main__"` block
4. Update this liaison document with the new algorithm

### Modifying Existing Algorithm
1. Ensure backward compatibility
2. Update docstring if behavior changes
3. Test with existing test cases

### Running Tests
```bash
python sorting.py  # Quick manual test
python -m pytest tests/  # Full test suite (when available)
```

## AI Agent Instructions

When receiving requests to modify this codebase:

1. **Understand the request**: Parse what algorithm or change is needed
2. **Check existing code**: Don't duplicate functionality
3. **Follow standards**: Use the template and coding standards above
4. **Update documentation**: Keep this liaison.md file current
5. **Test**: Ensure the code runs without errors

### Common Requests and Responses

| Request Type | Action |
|--------------|--------|
| "Add quicksort" | Add `quick_sort()` function following template |
| "Optimize bubble sort" | Improve existing implementation |
| "Add benchmarks" | Create benchmark comparison code |
| "Fix bug in X" | Locate and fix the issue |

## Contact

This repository is managed through an automated agent system.
Changes are made via Cursor Cloud Agent and synced automatically.
