"""
Binary heap implementations (MinHeap and MaxHeap).

This module provides complete binary heap data structures with standard
heap operations including insertion, deletion, heapify, and visualization.
"""

from typing import List, Optional, Any


class MinHeap:
    """
    Min-heap implementation using array-based binary tree representation.
    
    Properties:
        - Parent value <= child values (min-heap property)
        - Complete binary tree (fills left-to-right per level)
        - Root contains minimum element
    
    Array indexing (1-based):
        - Parent of node i: i // 2
        - Left child of node i: 2 * i
        - Right child of node i: 2 * i + 1
    
    Time Complexity:
        - Insert: O(log n)
        - Delete-min: O(log n)
        - Find-min: O(1)
        - Heapify: O(n)
    """
    
    def __init__(self, initial_data: Optional[List[Any]] = None):
        """
        Initialize a min-heap.
        
        Args:
            initial_data: Optional list of elements to heapify
        """
        # Use 1-based indexing; index 0 is unused
        self._heap: List[Any] = [None]
        self._size: int = 0
        
        if initial_data:
            self.build_heap(initial_data)
    
    def __len__(self) -> int:
        """Return the number of elements in the heap."""
        return self._size
    
    def __repr__(self) -> str:
        """Return string representation of the heap."""
        if self._size == 0:
            return "MinHeap([])"
        return f"MinHeap({self._heap[1:]})"
    
    def is_empty(self) -> bool:
        """Check if heap is empty."""
        return self._size == 0
    
    def find_min(self) -> Any:
        """
        Return minimum element (root) without removing it.
        
        Returns:
            Minimum element in the heap
            
        Raises:
            IndexError: If heap is empty
        """
        if self.is_empty():
            raise IndexError("find_min on empty heap")
        return self._heap[1]
    
    def insert(self, value: Any) -> None:
        """
        Insert a new element into the heap.
        
        Algorithm:
            1. Add element at next available position (bottom-right)
            2. Percolate up to restore heap property
        
        Args:
            value: Element to insert
        """
        self._heap.append(value)
        self._size += 1
        self._percolate_up(self._size)
    
    def delete_min(self) -> Any:
        """
        Remove and return the minimum element (root).
        
        Algorithm:
            1. Save root value to return
            2. Replace root with last element
            3. Remove last element
            4. Percolate down from root to restore heap property
        
        Returns:
            Minimum element that was removed
            
        Raises:
            IndexError: If heap is empty
        """
        if self.is_empty():
            raise IndexError("delete_min on empty heap")
        
        min_value = self._heap[1]
        
        # Replace root with last element
        self._heap[1] = self._heap[self._size]
        self._heap.pop()
        self._size -= 1
        
        # Restore heap property if heap is not empty
        if self._size > 0:
            self._percolate_down(1)
        
        return min_value
    
    def build_heap(self, data: List[Any]) -> None:
        """
        Build heap from list using Floyd's algorithm (bottom-up heapification).
        
        Algorithm:
            1. Copy all elements into array
            2. Starting from last non-leaf node, percolate down each node
        
        Time Complexity: O(n) - more efficient than n insertions
        
        Args:
            data: List of elements to heapify
        """
        self._heap = [None] + list(data)
        self._size = len(data)
        
        # Start from last non-leaf node and percolate down
        for i in range(self._size // 2, 0, -1):
            self._percolate_down(i)
    
    def _percolate_up(self, index: int) -> None:
        """
        Move element up the tree to restore heap property.
        
        Args:
            index: Position of element to percolate up
        """
        while index > 1:
            parent_index = index // 2
            if self._heap[index] < self._heap[parent_index]:
                # Swap with parent
                self._heap[index], self._heap[parent_index] = \
                    self._heap[parent_index], self._heap[index]
                index = parent_index
            else:
                break
    
    def _percolate_down(self, index: int) -> None:
        """
        Move element down the tree to restore heap property.
        
        Args:
            index: Position of element to percolate down
        """
        while 2 * index <= self._size:
            min_child_index = self._get_min_child(index)
            
            if self._heap[index] > self._heap[min_child_index]:
                # Swap with smaller child
                self._heap[index], self._heap[min_child_index] = \
                    self._heap[min_child_index], self._heap[index]
                index = min_child_index
            else:
                break
    
    def _get_min_child(self, index: int) -> int:
        """
        Find index of smaller child.
        
        Args:
            index: Parent node index
            
        Returns:
            Index of smaller child node
        """
        left_child = 2 * index
        right_child = 2 * index + 1
        
        # If only left child exists, return it
        if right_child > self._size:
            return left_child
        
        # Return index of smaller child
        if self._heap[left_child] < self._heap[right_child]:
            return left_child
        return right_child
    
    def to_list(self) -> List[Any]:
        """
        Return array representation of heap (1-based indexing preserved).
        
        Returns:
            List containing heap elements starting at index 1
        """
        return self._heap[1:]
    
    def visualize_tree(self, index: int = 1, prefix: str = "", is_tail: bool = True) -> str:
        """
        Generate tree visualization of the heap structure.
        
        Args:
            index: Current node index (default: root)
            prefix: String prefix for tree branches
            is_tail: Whether this is the last child
            
        Returns:
            String representation of tree structure
        """
        if index > self._size:
            return ""
        
        result = []
        
        # Add right subtree first (appears above in visualization)
        right_child = 2 * index + 1
        if right_child <= self._size:
            new_prefix = prefix + ("    " if is_tail else "│   ")
            result.append(self.visualize_tree(right_child, new_prefix, False))
        
        # Add current node
        connector = "└── " if is_tail else "┌── "
        result.append(f"{prefix}{connector}{self._heap[index]}\n")
        
        # Add left subtree
        left_child = 2 * index
        if left_child <= self._size:
            new_prefix = prefix + ("    " if is_tail else "│   ")
            result.append(self.visualize_tree(left_child, new_prefix, True))
        
        return "".join(result)


class MaxHeap:
    """
    Max-heap implementation using array-based binary tree representation.
    
    Properties:
        - Parent value >= child values (max-heap property)
        - Complete binary tree (fills left-to-right per level)
        - Root contains maximum element
    
    Array indexing (1-based):
        - Parent of node i: i // 2
        - Left child of node i: 2 * i
        - Right child of node i: 2 * i + 1
    
    Time Complexity:
        - Insert: O(log n)
        - Delete-max: O(log n)
        - Find-max: O(1)
        - Heapify: O(n)
    """
    
    def __init__(self, initial_data: Optional[List[Any]] = None):
        """
        Initialize a max-heap.
        
        Args:
            initial_data: Optional list of elements to heapify
        """
        # Use 1-based indexing; index 0 is unused
        self._heap: List[Any] = [None]
        self._size: int = 0
        
        if initial_data:
            self.build_heap(initial_data)
    
    def __len__(self) -> int:
        """Return the number of elements in the heap."""
        return self._size
    
    def __repr__(self) -> str:
        """Return string representation of the heap."""
        if self._size == 0:
            return "MaxHeap([])"
        return f"MaxHeap({self._heap[1:]})"
    
    def is_empty(self) -> bool:
        """Check if heap is empty."""
        return self._size == 0
    
    def find_max(self) -> Any:
        """
        Return maximum element (root) without removing it.
        
        Returns:
            Maximum element in the heap
            
        Raises:
            IndexError: If heap is empty
        """
        if self.is_empty():
            raise IndexError("find_max on empty heap")
        return self._heap[1]
    
    def insert(self, value: Any) -> None:
        """
        Insert a new element into the heap.
        
        Algorithm:
            1. Add element at next available position (bottom-right)
            2. Percolate up to restore heap property
        
        Args:
            value: Element to insert
        """
        self._heap.append(value)
        self._size += 1
        self._percolate_up(self._size)
    
    def delete_max(self) -> Any:
        """
        Remove and return the maximum element (root).
        
        Algorithm:
            1. Save root value to return
            2. Replace root with last element
            3. Remove last element
            4. Percolate down from root to restore heap property
        
        Returns:
            Maximum element that was removed
            
        Raises:
            IndexError: If heap is empty
        """
        if self.is_empty():
            raise IndexError("delete_max on empty heap")
        
        max_value = self._heap[1]
        
        # Replace root with last element
        self._heap[1] = self._heap[self._size]
        self._heap.pop()
        self._size -= 1
        
        # Restore heap property if heap is not empty
        if self._size > 0:
            self._percolate_down(1)
        
        return max_value
    
    def build_heap(self, data: List[Any]) -> None:
        """
        Build heap from list using Floyd's algorithm (bottom-up heapification).
        
        Algorithm:
            1. Copy all elements into array
            2. Starting from last non-leaf node, percolate down each node
        
        Time Complexity: O(n) - more efficient than n insertions
        
        Args:
            data: List of elements to heapify
        """
        self._heap = [None] + list(data)
        self._size = len(data)
        
        # Start from last non-leaf node and percolate down
        for i in range(self._size // 2, 0, -1):
            self._percolate_down(i)
    
    def _percolate_up(self, index: int) -> None:
        """
        Move element up the tree to restore heap property.
        
        Args:
            index: Position of element to percolate up
        """
        while index > 1:
            parent_index = index // 2
            if self._heap[index] > self._heap[parent_index]:
                # Swap with parent
                self._heap[index], self._heap[parent_index] = \
                    self._heap[parent_index], self._heap[index]
                index = parent_index
            else:
                break
    
    def _percolate_down(self, index: int) -> None:
        """
        Move element down the tree to restore heap property.
        
        Args:
            index: Position of element to percolate down
        """
        while 2 * index <= self._size:
            max_child_index = self._get_max_child(index)
            
            if self._heap[index] < self._heap[max_child_index]:
                # Swap with larger child
                self._heap[index], self._heap[max_child_index] = \
                    self._heap[max_child_index], self._heap[index]
                index = max_child_index
            else:
                break
    
    def _get_max_child(self, index: int) -> int:
        """
        Find index of larger child.
        
        Args:
            index: Parent node index
            
        Returns:
            Index of larger child node
        """
        left_child = 2 * index
        right_child = 2 * index + 1
        
        # If only left child exists, return it
        if right_child > self._size:
            return left_child
        
        # Return index of larger child
        if self._heap[left_child] > self._heap[right_child]:
            return left_child
        return right_child
    
    def to_list(self) -> List[Any]:
        """
        Return array representation of heap (1-based indexing preserved).
        
        Returns:
            List containing heap elements starting at index 1
        """
        return self._heap[1:]
    
    def visualize_tree(self, index: int = 1, prefix: str = "", is_tail: bool = True) -> str:
        """
        Generate tree visualization of the heap structure.
        
        Args:
            index: Current node index (default: root)
            prefix: String prefix for tree branches
            is_tail: Whether this is the last child
            
        Returns:
            String representation of tree structure
        """
        if index > self._size:
            return ""
        
        result = []
        
        # Add right subtree first (appears above in visualization)
        right_child = 2 * index + 1
        if right_child <= self._size:
            new_prefix = prefix + ("    " if is_tail else "│   ")
            result.append(self.visualize_tree(right_child, new_prefix, False))
        
        # Add current node
        connector = "└── " if is_tail else "┌── "
        result.append(f"{prefix}{connector}{self._heap[index]}\n")
        
        # Add left subtree
        left_child = 2 * index
        if left_child <= self._size:
            new_prefix = prefix + ("    " if is_tail else "│   ")
            result.append(self.visualize_tree(left_child, new_prefix, True))
        
        return "".join(result)
