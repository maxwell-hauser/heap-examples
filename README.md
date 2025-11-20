# Heap Examples

Educational binary heap implementations with comprehensive documentation, examples, and tests.

## Overview

This package provides complete implementations of MinHeap and MaxHeap data structures with detailed examples and educational materials. Perfect for learning heap algorithms, priority queues, and heap sort.

## Features

- **MinHeap**: Maintains minimum element at root with O(log n) operations
- **MaxHeap**: Maintains maximum element at root with O(log n) operations
- **Comprehensive Operations**: Insert, delete, find-min/max, build-heap, visualization
- **Educational Focus**: Well-documented code with step-by-step explanations
- **Interactive CLI**: Demonstrations of heap operations and use cases
- **Complete Test Suite**: Extensive tests covering edge cases and correctness

## Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/maxwell-hauser/heap-examples.git
cd heap-examples

# Install the package
pip install -e .
```

### Requirements

- Python 3.9 or higher
- pytest (for running tests)

## Quick Start

### Basic Usage

```python
from heap_examples import MinHeap, MaxHeap

# Create a min-heap
min_heap = MinHeap([5, 7, 9, 16, 11, 12, 14])
print(f"Minimum: {min_heap.find_min()}")  # Output: 5

# Insert new element
min_heap.insert(3)
print(f"New minimum: {min_heap.find_min()}")  # Output: 3

# Remove minimum
deleted = min_heap.delete_min()
print(f"Removed: {deleted}")  # Output: 3

# Create a max-heap
max_heap = MaxHeap([5, 7, 9, 16, 11, 12, 14])
print(f"Maximum: {max_heap.find_max()}")  # Output: 16

# Visualize tree structure
print(min_heap.visualize_tree())
```

### Running the Demo

```bash
# Run interactive demonstrations
heap-demo

# Or run directly with Python
python -m heap_examples.cli
```

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_heap.py
```

## Time Complexity Analysis

### MinHeap & MaxHeap Operations

| Operation       | Time Complexity | Description                                      |
|-----------------|-----------------|--------------------------------------------------|
| `insert()`      | O(log n)        | Add element and percolate up                     |
| `delete_min()`  | O(log n)        | Remove root and percolate down                   |
| `delete_max()`  | O(log n)        | Remove root and percolate down                   |
| `find_min()`    | O(1)            | Return minimum element (root)                    |
| `find_max()`    | O(1)            | Return maximum element (root)                    |
| `build_heap()`  | O(n)            | Build heap from array (Floyd's algorithm)        |
| `is_empty()`    | O(1)            | Check if heap is empty                           |
| `len()`         | O(1)            | Get number of elements                           |

### Space Complexity

- **Storage**: O(n) - Array-based representation with 1-based indexing
- **Auxiliary Space**: O(1) - All operations use constant extra space

## Use Cases

### 1. Priority Queue

```python
from heap_examples import MinHeap

# Task scheduling with priorities (lower = higher priority)
tasks = MinHeap()
tasks.insert((1, "Fix critical bug"))
tasks.insert((3, "Write documentation"))
tasks.insert((2, "Review pull request"))

# Process tasks by priority
while not tasks.is_empty():
    priority, task = tasks.delete_min()
    print(f"Processing: {task}")
```

### 2. Finding Top K Elements

```python
from heap_examples import MaxHeap

# Find top 3 largest numbers
numbers = [15, 23, 8, 42, 16, 4, 35, 19, 27, 12]
max_heap = MaxHeap(numbers)

top_3 = [max_heap.delete_max() for _ in range(3)]
print(f"Top 3: {top_3}")  # Output: [42, 35, 27]
```

### 3. Heap Sort

```python
from heap_examples import MinHeap

# Sort array using heap
unsorted = [9, 5, 6, 2, 3, 7, 1, 4, 8]
heap = MinHeap(unsorted)

sorted_array = []
while not heap.is_empty():
    sorted_array.append(heap.delete_min())

print(sorted_array)  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### 4. Running Median

```python
from heap_examples import MinHeap, MaxHeap

# Track median in streaming data
max_heap_lower = MaxHeap()  # Stores lower half
min_heap_upper = MinHeap()  # Stores upper half

for num in [5, 15, 1, 3, 9]:
    # Add to appropriate heap and balance
    # Calculate median from heap roots
    pass  # See cli.py for complete implementation
```

## API Reference

### MinHeap

```python
class MinHeap:
    def __init__(self, initial_data: Optional[List[Any]] = None)
    def insert(self, value: Any) -> None
    def delete_min(self) -> Any
    def find_min(self) -> Any
    def build_heap(self, data: List[Any]) -> None
    def is_empty(self) -> bool
    def to_list(self) -> List[Any]
    def visualize_tree(self) -> str
```

### MaxHeap

```python
class MaxHeap:
    def __init__(self, initial_data: Optional[List[Any]] = None)
    def insert(self, value: Any) -> None
    def delete_max(self) -> Any
    def find_max(self) -> Any
    def build_heap(self, data: List[Any]) -> None
    def is_empty(self) -> bool
    def to_list(self) -> List[Any]
    def visualize_tree(self) -> str
```

## Array Representation

Heaps use 1-based array indexing with the following relationships:

- **Parent of node i**: `i // 2`
- **Left child of node i**: `2 * i`
- **Right child of node i**: `2 * i + 1`

Example heap: `[_, 5, 7, 9, 16, 11, 12, 14]`

```
        5
       / \
      7   9
     / \ / \
   16 11 12 14
```

## Test Coverage

The test suite includes:

- **Empty Heap Tests**: Operations on empty heaps with proper error handling
- **Single Element Tests**: Edge case behavior with one element
- **Multiple Element Tests**: Standard operations with various data sizes
- **Order Tests**: Ascending, descending, and random insertion orders
- **Property Tests**: Verification of heap property maintenance
- **Build-Heap Tests**: Floyd's algorithm correctness and efficiency
- **Edge Cases**: Duplicates, negative numbers, and special values
- **Comparison Tests**: MinHeap vs MaxHeap behavioral differences

Run tests with:

```bash
pytest tests/test_heap.py -v
```

## Educational Materials

The `heap_examples` folder contains detailed problem walkthroughs:

- **heap_example_1.md**: Binary min-heap deletion and insertion operations with step-by-step analysis

## Project Structure

```
heap_examples/
├── src/
│   └── heap_examples/
│       ├── __init__.py       # Package initialization
│       ├── heap.py           # MinHeap and MaxHeap implementations
│       └── cli.py            # Interactive demonstrations
├── tests/
│   └── test_heap.py          # Comprehensive test suite
├── scripts/
│   └── verify.ps1            # PowerShell verification script
├── .github/
│   └── workflows/
│       ├── ci.yml            # Continuous integration
│       └── release.yml       # Release automation
├── heap_example_1.md         # Educational examples
├── pyproject.toml            # Project configuration
├── LICENSE                   # MIT License
└── README.md                 # This file
```

## Development

### Running Verification

```bash
# PowerShell verification script (installs package and runs tests)
.\scripts\verify.ps1
```

### Contributing

Contributions are welcome! Please ensure:

1. All tests pass: `pytest tests/`
2. Code follows existing style and documentation standards
3. New features include corresponding tests
4. Docstrings are complete and accurate

## Authorship

Authored 20 November, 2025 by Maxwell Hauser

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Additional Resources

- **Heap Sort Algorithm**: O(n log n) sorting using heap operations
- **Priority Queue Applications**: Task scheduling, event simulation, graph algorithms
- **Heap Construction**: Floyd's O(n) bottom-up heapification vs O(n log n) repeated insertions
- **Binary Tree Properties**: Complete binary tree structure and array representation

## Support

For issues, questions, or contributions, please visit the GitHub repository or contact the author through https://www.ambersartisanalknits.com
