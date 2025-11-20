"""
Comprehensive test suite for heap implementations.

Tests cover MinHeap and MaxHeap operations including edge cases,
error handling, and algorithm correctness.
"""

import pytest
from heap_examples.heap import MinHeap, MaxHeap


class TestMinHeap:
    """Test cases for MinHeap implementation."""
    
    def test_initialization_empty(self):
        """Test creating an empty min-heap."""
        heap = MinHeap()
        assert heap.is_empty()
        assert len(heap) == 0
        assert repr(heap) == "MinHeap([])"
    
    def test_initialization_with_data(self):
        """Test creating a min-heap from initial data."""
        data = [5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23]
        heap = MinHeap(data)
        assert not heap.is_empty()
        assert len(heap) == len(data)
        assert heap.find_min() == 5
    
    def test_insert_single_element(self):
        """Test inserting a single element."""
        heap = MinHeap()
        heap.insert(10)
        assert len(heap) == 1
        assert heap.find_min() == 10
    
    def test_insert_multiple_elements(self):
        """Test inserting multiple elements maintains heap property."""
        heap = MinHeap()
        values = [15, 10, 20, 8, 25]
        for val in values:
            heap.insert(val)
        
        assert len(heap) == 5
        assert heap.find_min() == 8
    
    def test_insert_ascending_order(self):
        """Test inserting elements in ascending order."""
        heap = MinHeap()
        for i in range(1, 11):
            heap.insert(i)
        
        assert len(heap) == 10
        assert heap.find_min() == 1
    
    def test_insert_descending_order(self):
        """Test inserting elements in descending order."""
        heap = MinHeap()
        for i in range(10, 0, -1):
            heap.insert(i)
        
        assert len(heap) == 10
        assert heap.find_min() == 1
    
    def test_delete_min_single_element(self):
        """Test delete-min on heap with one element."""
        heap = MinHeap([42])
        min_val = heap.delete_min()
        assert min_val == 42
        assert heap.is_empty()
    
    def test_delete_min_multiple_elements(self):
        """Test delete-min removes minimum element and maintains heap property."""
        heap = MinHeap([5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23])
        min_val = heap.delete_min()
        assert min_val == 5
        assert heap.find_min() == 7
        assert len(heap) == 11
    
    def test_delete_min_returns_sorted_order(self):
        """Test that repeated delete-min returns elements in sorted order."""
        data = [15, 10, 20, 8, 25, 5, 30]
        heap = MinHeap(data)
        sorted_data = []
        
        while not heap.is_empty():
            sorted_data.append(heap.delete_min())
        
        assert sorted_data == sorted(data)
    
    def test_delete_min_empty_heap_raises_error(self):
        """Test that delete-min on empty heap raises IndexError."""
        heap = MinHeap()
        with pytest.raises(IndexError, match="delete_min on empty heap"):
            heap.delete_min()
    
    def test_find_min_empty_heap_raises_error(self):
        """Test that find-min on empty heap raises IndexError."""
        heap = MinHeap()
        with pytest.raises(IndexError, match="find_min on empty heap"):
            heap.find_min()
    
    def test_find_min_does_not_remove_element(self):
        """Test that find-min does not modify the heap."""
        heap = MinHeap([10, 20, 30])
        min_val = heap.find_min()
        assert min_val == 10
        assert len(heap) == 3
        assert heap.find_min() == 10
    
    def test_build_heap_unordered_data(self):
        """Test building heap from unordered data."""
        data = [9, 5, 6, 2, 3, 7, 1, 4, 8]
        heap = MinHeap()
        heap.build_heap(data)
        
        assert len(heap) == len(data)
        assert heap.find_min() == 1
        
        # Verify heap property by extracting all elements
        sorted_result = []
        while not heap.is_empty():
            sorted_result.append(heap.delete_min())
        assert sorted_result == sorted(data)
    
    def test_to_list(self):
        """Test converting heap to list representation."""
        data = [5, 7, 9, 16, 11]
        heap = MinHeap(data)
        heap_list = heap.to_list()
        assert len(heap_list) == len(data)
        assert heap_list[0] == heap.find_min()
    
    def test_visualize_tree(self):
        """Test tree visualization output format."""
        heap = MinHeap([5, 7, 9, 16, 11])
        tree_str = heap.visualize_tree()
        assert "5" in tree_str
        assert "7" in tree_str
        assert "9" in tree_str
        assert isinstance(tree_str, str)
    
    def test_heap_with_duplicates(self):
        """Test heap handles duplicate values correctly."""
        heap = MinHeap([5, 3, 5, 1, 3, 1])
        assert heap.find_min() == 1
        
        extracted = []
        while not heap.is_empty():
            extracted.append(heap.delete_min())
        assert extracted == [1, 1, 3, 3, 5, 5]
    
    def test_heap_with_negative_numbers(self):
        """Test heap handles negative numbers correctly."""
        heap = MinHeap([10, -5, 0, 20, -15])
        assert heap.find_min() == -15
        assert heap.delete_min() == -15
        assert heap.find_min() == -5


class TestMaxHeap:
    """Test cases for MaxHeap implementation."""
    
    def test_initialization_empty(self):
        """Test creating an empty max-heap."""
        heap = MaxHeap()
        assert heap.is_empty()
        assert len(heap) == 0
        assert repr(heap) == "MaxHeap([])"
    
    def test_initialization_with_data(self):
        """Test creating a max-heap from initial data."""
        data = [5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23]
        heap = MaxHeap(data)
        assert not heap.is_empty()
        assert len(heap) == len(data)
        assert heap.find_max() == 31
    
    def test_insert_single_element(self):
        """Test inserting a single element."""
        heap = MaxHeap()
        heap.insert(10)
        assert len(heap) == 1
        assert heap.find_max() == 10
    
    def test_insert_multiple_elements(self):
        """Test inserting multiple elements maintains heap property."""
        heap = MaxHeap()
        values = [15, 10, 20, 8, 25]
        for val in values:
            heap.insert(val)
        
        assert len(heap) == 5
        assert heap.find_max() == 25
    
    def test_insert_ascending_order(self):
        """Test inserting elements in ascending order."""
        heap = MaxHeap()
        for i in range(1, 11):
            heap.insert(i)
        
        assert len(heap) == 10
        assert heap.find_max() == 10
    
    def test_insert_descending_order(self):
        """Test inserting elements in descending order."""
        heap = MaxHeap()
        for i in range(10, 0, -1):
            heap.insert(i)
        
        assert len(heap) == 10
        assert heap.find_max() == 10
    
    def test_delete_max_single_element(self):
        """Test delete-max on heap with one element."""
        heap = MaxHeap([42])
        max_val = heap.delete_max()
        assert max_val == 42
        assert heap.is_empty()
    
    def test_delete_max_multiple_elements(self):
        """Test delete-max removes maximum element and maintains heap property."""
        heap = MaxHeap([5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23])
        max_val = heap.delete_max()
        assert max_val == 31
        assert heap.find_max() == 23
        assert len(heap) == 11
    
    def test_delete_max_returns_reverse_sorted_order(self):
        """Test that repeated delete-max returns elements in reverse sorted order."""
        data = [15, 10, 20, 8, 25, 5, 30]
        heap = MaxHeap(data)
        sorted_data = []
        
        while not heap.is_empty():
            sorted_data.append(heap.delete_max())
        
        assert sorted_data == sorted(data, reverse=True)
    
    def test_delete_max_empty_heap_raises_error(self):
        """Test that delete-max on empty heap raises IndexError."""
        heap = MaxHeap()
        with pytest.raises(IndexError, match="delete_max on empty heap"):
            heap.delete_max()
    
    def test_find_max_empty_heap_raises_error(self):
        """Test that find-max on empty heap raises IndexError."""
        heap = MaxHeap()
        with pytest.raises(IndexError, match="find_max on empty heap"):
            heap.find_max()
    
    def test_find_max_does_not_remove_element(self):
        """Test that find-max does not modify the heap."""
        heap = MaxHeap([10, 20, 30])
        max_val = heap.find_max()
        assert max_val == 30
        assert len(heap) == 3
        assert heap.find_max() == 30
    
    def test_build_heap_unordered_data(self):
        """Test building heap from unordered data."""
        data = [9, 5, 6, 2, 3, 7, 1, 4, 8]
        heap = MaxHeap()
        heap.build_heap(data)
        
        assert len(heap) == len(data)
        assert heap.find_max() == 9
        
        # Verify heap property by extracting all elements
        sorted_result = []
        while not heap.is_empty():
            sorted_result.append(heap.delete_max())
        assert sorted_result == sorted(data, reverse=True)
    
    def test_to_list(self):
        """Test converting heap to list representation."""
        data = [5, 7, 9, 16, 11]
        heap = MaxHeap(data)
        heap_list = heap.to_list()
        assert len(heap_list) == len(data)
        assert heap_list[0] == heap.find_max()
    
    def test_visualize_tree(self):
        """Test tree visualization output format."""
        heap = MaxHeap([5, 7, 9, 16, 11])
        tree_str = heap.visualize_tree()
        assert "16" in tree_str
        assert "7" in tree_str
        assert isinstance(tree_str, str)
    
    def test_heap_with_duplicates(self):
        """Test heap handles duplicate values correctly."""
        heap = MaxHeap([5, 3, 5, 1, 3, 1])
        assert heap.find_max() == 5
        
        extracted = []
        while not heap.is_empty():
            extracted.append(heap.delete_max())
        assert extracted == [5, 5, 3, 3, 1, 1]
    
    def test_heap_with_negative_numbers(self):
        """Test heap handles negative numbers correctly."""
        heap = MaxHeap([10, -5, 0, 20, -15])
        assert heap.find_max() == 20
        assert heap.delete_max() == 20
        assert heap.find_max() == 10


class TestHeapComparison:
    """Test cases comparing MinHeap and MaxHeap behavior."""
    
    def test_same_data_opposite_order(self):
        """Test that min-heap and max-heap extract in opposite order."""
        data = [15, 10, 20, 8, 25, 5, 30]
        min_heap = MinHeap(data)
        max_heap = MaxHeap(data)
        
        min_order = []
        max_order = []
        
        while not min_heap.is_empty():
            min_order.append(min_heap.delete_min())
            max_order.append(max_heap.delete_max())
        
        assert min_order == sorted(data)
        assert max_order == sorted(data, reverse=True)
    
    def test_heap_size_consistency(self):
        """Test that both heap types maintain size correctly."""
        data = [1, 2, 3, 4, 5]
        min_heap = MinHeap(data)
        max_heap = MaxHeap(data)
        
        assert len(min_heap) == len(max_heap) == len(data)
        
        min_heap.insert(6)
        max_heap.insert(6)
        assert len(min_heap) == len(max_heap) == len(data) + 1
        
        min_heap.delete_min()
        max_heap.delete_max()
        assert len(min_heap) == len(max_heap) == len(data)
