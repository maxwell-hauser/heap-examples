"""
Interactive command-line demonstration of heap operations.

This CLI showcases MinHeap and MaxHeap functionality with practical examples
including heap construction, insertion, deletion, and visualization.
"""

import sys
from heap_examples.heap import MinHeap, MaxHeap

# Set UTF-8 encoding for Windows console
if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')


def print_section(title: str) -> None:
    """Print formatted section header."""
    print(f"\n{'=' * 70}")
    print(f"{title.center(70)}")
    print(f"{'=' * 70}\n")


def demo_min_heap() -> None:
    """Demonstrate MinHeap operations."""
    print_section("MIN-HEAP DEMONSTRATION")
    
    # Create min-heap from data
    print("Creating min-heap from initial data:")
    data = [5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23]
    print(f"Input: {data}\n")
    
    min_heap = MinHeap(data)
    print(f"Heap array (1-based): {min_heap.to_list()}")
    print(f"Heap size: {len(min_heap)}")
    print(f"Minimum element: {min_heap.find_min()}\n")
    
    print("Tree structure:")
    print(min_heap.visualize_tree())
    
    # Delete minimum
    print("\nDeleting minimum element:")
    deleted = min_heap.delete_min()
    print(f"Deleted: {deleted}")
    print(f"New minimum: {min_heap.find_min()}")
    print(f"Updated array: {min_heap.to_list()}\n")
    
    print("Updated tree structure:")
    print(min_heap.visualize_tree())
    
    # Insert new element
    print("\nInserting new element: 4")
    min_heap.insert(4)
    print(f"New minimum: {min_heap.find_min()}")
    print(f"Updated array: {min_heap.to_list()}\n")
    
    print("Updated tree structure:")
    print(min_heap.visualize_tree())
    
    # Extract all elements in sorted order
    print("\nExtracting all elements (demonstrates heap sort):")
    sorted_elements = []
    while not min_heap.is_empty():
        sorted_elements.append(min_heap.delete_min())
    print(f"Sorted order: {sorted_elements}")


def demo_max_heap() -> None:
    """Demonstrate MaxHeap operations."""
    print_section("MAX-HEAP DEMONSTRATION")
    
    # Create max-heap from data
    print("Creating max-heap from initial data:")
    data = [5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23]
    print(f"Input: {data}\n")
    
    max_heap = MaxHeap(data)
    print(f"Heap array (1-based): {max_heap.to_list()}")
    print(f"Heap size: {len(max_heap)}")
    print(f"Maximum element: {max_heap.find_max()}\n")
    
    print("Tree structure:")
    print(max_heap.visualize_tree())
    
    # Delete maximum
    print("\nDeleting maximum element:")
    deleted = max_heap.delete_max()
    print(f"Deleted: {deleted}")
    print(f"New maximum: {max_heap.find_max()}")
    print(f"Updated array: {max_heap.to_list()}\n")
    
    print("Updated tree structure:")
    print(max_heap.visualize_tree())
    
    # Insert new element
    print("\nInserting new element: 50")
    max_heap.insert(50)
    print(f"New maximum: {max_heap.find_max()}")
    print(f"Updated array: {max_heap.to_list()}\n")
    
    print("Updated tree structure:")
    print(max_heap.visualize_tree())
    
    # Extract all elements in reverse sorted order
    print("\nExtracting all elements (demonstrates reverse heap sort):")
    sorted_elements = []
    while not max_heap.is_empty():
        sorted_elements.append(max_heap.delete_max())
    print(f"Reverse sorted order: {sorted_elements}")


def demo_build_heap_comparison() -> None:
    """Demonstrate build-heap efficiency."""
    print_section("BUILD-HEAP ALGORITHM (Floyd's Method)")
    
    print("Comparing build-heap (O(n)) vs repeated insertions (O(n log n)):\n")
    
    unordered_data = [9, 5, 6, 2, 3, 7, 1, 4, 8, 10]
    print(f"Unordered input: {unordered_data}\n")
    
    # Build heap directly
    print("Method 1: build_heap() - O(n) complexity")
    heap1 = MinHeap()
    heap1.build_heap(unordered_data)
    print(f"Result: {heap1.to_list()}")
    print("Tree structure:")
    print(heap1.visualize_tree())
    
    # Insert elements one by one
    print("\nMethod 2: Repeated insert() - O(n log n) complexity")
    heap2 = MinHeap()
    for val in unordered_data:
        heap2.insert(val)
    print(f"Result: {heap2.to_list()}")
    print("Tree structure:")
    print(heap2.visualize_tree())
    
    print("Both methods produce valid heaps, but build_heap is more efficient!")


def demo_practical_use_cases() -> None:
    """Demonstrate practical heap use cases."""
    print_section("PRACTICAL USE CASES")
    
    # Priority queue simulation
    print("Use Case 1: Priority Queue (Task Scheduling)")
    print("Tasks with priorities (lower number = higher priority):\n")
    
    tasks = [
        (3, "Write documentation"),
        (1, "Fix critical bug"),
        (5, "Update dependencies"),
        (2, "Review pull request"),
        (4, "Refactor code")
    ]
    
    task_queue = MinHeap()
    for priority, task in tasks:
        task_queue.insert((priority, task))
        print(f"  Added: [{priority}] {task}")
    
    print("\nProcessing tasks by priority:")
    while not task_queue.is_empty():
        priority, task = task_queue.delete_min()
        print(f"  Executing: [{priority}] {task}")
    
    # Finding top K elements
    print("\n\nUse Case 2: Finding Top K Largest Elements")
    numbers = [15, 23, 8, 42, 16, 4, 35, 19, 27, 12]
    k = 3
    print(f"Numbers: {numbers}")
    print(f"Find top {k} largest:\n")
    
    max_heap = MaxHeap(numbers)
    top_k = []
    for _ in range(k):
        top_k.append(max_heap.delete_max())
    
    print(f"Top {k} largest elements: {top_k}")
    
    # Median finding with two heaps
    print("\n\nUse Case 3: Running Median (Streaming Data)")
    print("Simulating data stream: [5, 15, 1, 3, 9]\n")
    
    stream = [5, 15, 1, 3, 9]
    max_heap_lower = MaxHeap()  # Stores lower half
    min_heap_upper = MinHeap()  # Stores upper half
    
    for num in stream:
        # Add to appropriate heap
        if not max_heap_lower.is_empty() and num < max_heap_lower.find_max():
            max_heap_lower.insert(num)
        else:
            min_heap_upper.insert(num)
        
        # Balance heaps
        if len(max_heap_lower) > len(min_heap_upper) + 1:
            min_heap_upper.insert(max_heap_lower.delete_max())
        elif len(min_heap_upper) > len(max_heap_lower) + 1:
            max_heap_lower.insert(min_heap_upper.delete_min())
        
        # Calculate median
        if len(max_heap_lower) > len(min_heap_upper):
            median = max_heap_lower.find_max()
        elif len(min_heap_upper) > len(max_heap_lower):
            median = min_heap_upper.find_min()
        else:
            median = (max_heap_lower.find_max() + min_heap_upper.find_min()) / 2
        
        print(f"  Added {num}, current median: {median}")


def main() -> None:
    """Run all heap demonstrations."""
    print("\n" + "=" * 70)
    print("HEAP DATA STRUCTURE DEMONSTRATIONS".center(70))
    print("Educational examples of binary heap operations".center(70))
    print("=" * 70)
    
    demo_min_heap()
    demo_max_heap()
    demo_build_heap_comparison()
    demo_practical_use_cases()
    
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE".center(70))
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
