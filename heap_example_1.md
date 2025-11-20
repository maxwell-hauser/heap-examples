# Binary Min-Heap: Deletion and Insertion Operations

## Problem Statement

Consider the minimum heap represented by the following array:

```text
[ _, 5, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20, 23 ]
```

**Note:** Index 0 is unused; the heap starts at index 1 with root = 5.

### Tree Visualization

```
            5
          /   \
        7       9
       / \     / \
     16  11  12  14
     / \  / \
   31 18 19 20
   /
  23
```

### Questions

**Part A:** Show the array representation after deleting the minimum value (heap reduction). Show values starting at index 1.

**Part B:** What is the maximum number of swaps required to insert an element into a heap with n elements? Explain your reasoning.

---

## Solution

### Part A: Delete-Min Operation

The delete-min operation removes the root (minimum element) and restores the heap property.

**Step 1: Remove the Root**
- Minimum element = 5
- Remove it from position 1

**Step 2: Replace Root with Last Element**
- Move last element (23) to root position
- Temporary array: `[_, 23, 7, 9, 16, 11, 12, 14, 31, 18, 19, 20]`

**Step 3: Percolate Down (Heapify)**

Restore min-heap property by comparing with children and swapping with smaller child:

1. **At index 1:** Compare 23 with children (7, 9)
   - Smallest child = 7
   - Swap 23 ↔ 7
   - Array: `[_, 7, 23, 9, 16, 11, 12, 14, 31, 18, 19, 20]`

2. **At index 2:** Compare 23 with children (16, 11)
   - Smallest child = 11
   - Swap 23 ↔ 11
   - Array: `[_, 7, 11, 9, 16, 23, 12, 14, 31, 18, 19, 20]`

3. **At index 5:** Compare 23 with children (19, 20)
   - Smallest child = 19
   - Swap 23 ↔ 19
   - Array: `[_, 7, 11, 9, 16, 19, 12, 14, 31, 18, 23, 20]`

4. **At index 10:** Compare 23 with child (20)
   - Child 20 < parent 23, but 23 is already in correct position
   - No swap needed

**Final Result:**

```text
7, 11, 9, 16, 19, 12, 14, 31, 18, 23, 20
```

---

### Part B: Maximum Swaps on Insertion

**Insertion Algorithm:**

1. Place new element at the next available leaf position (bottom level, leftmost)
2. Percolate up by swapping with parent until heap property is restored

**Worst-Case Analysis:**

The worst case occurs when the inserted element is smaller than all existing elements, requiring it to bubble all the way up to become the new root.

**Height of Binary Heap:**

For a heap with n elements:
- Height h = ⌊log₂(n)⌋
- This is because a complete binary tree with n nodes has height logarithmic in n

**Maximum Number of Swaps:**

The element can swap at most once per level as it moves from a leaf to the root.

**Answer:** Maximum swaps = **⌊log₂(n)⌋**

**Example:** For n = 1000 elements:
- Height = ⌊log₂(1000)⌋ = 9
- Maximum swaps = 9

---

## General Heap Operation Patterns

### Min-Heap Operations

| Operation  | Algorithm                                    | Time Complexity |
|------------|----------------------------------------------|-----------------|
| Insert     | Add at bottom, percolate up                  | O(log n)        |
| Delete-Min | Replace root with last, percolate down       | O(log n)        |
| Find-Min   | Return root element                          | O(1)            |
| Build-Heap | Floyd's algorithm (bottom-up heapification)  | O(n)            |

### Key Properties

**Min-Heap Property:** Every parent node has a value less than or equal to its children.

**Array Representation:** For element at index i:
- Left child: `2i`
- Right child: `2i + 1`
- Parent: `⌊i/2⌋`

**Complete Binary Tree:** All levels filled except possibly the last, which fills left-to-right.

---

## Summary

**Part A Answer:**
```text
7, 11, 9, 16, 19, 12, 14, 31, 18, 23, 20
```

**Part B Answer:** The maximum number of swaps is **⌊log₂(n)⌋**, equal to the height of the heap, because in the worst case an inserted element must percolate up from a leaf to the root.
