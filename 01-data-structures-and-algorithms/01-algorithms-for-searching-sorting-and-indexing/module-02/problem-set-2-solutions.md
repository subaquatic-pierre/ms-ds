# Problem Set 2: Worked Solutions

Topics: heaps, and building data structures from arrays and heaps.

*Checked: the code passes the notebook's visible tests. Written answers and complexities are reasoned, not machine-checked.*

## Problem 1: Least-k elements

Keep `A` (sorted, the `k` smallest) and `H` (min-heap, everything else). Every element of `A` is `<=` every element of `H`.

### (A) Insert `j`

**Idea:** compare with the largest of the small ones, `A[k-1]`.

```text
if j < A[k-1]:            # j belongs in A
    evicted = remove last of A
    insert j into A in sorted position
    heap-insert evicted into H
else:                     # j belongs in H
    heap-insert j into H
```

**Complexity:** Θ(k + log n) worst case (shift in `A`, then a heap insert).

### (B) Delete index `j` from `A`

**Idea:** remove it, then promote the smallest element of `H`. That element is `>=` everything in `A`, so it goes at the end.

```text
remove A[j], shifting later elements left
x = delete-min(H)
append x to A
```

**Complexity:** Θ(k + log n). If `H` is empty there is nothing to promote.

### (C) Code: `MinHeap`

**Idea:** a complete binary tree in an array, root at index 1. Parent of `i` is `i//2`, children are `2i` and `2i+1`. Insert adds at the end and bubbles up. Delete-min moves the last element to the root and bubbles down.

```python
class MinHeap:
    def __init__(self):
        self.H = [None]

    def size(self):
        return len(self.H) - 1

    def __repr__(self):
        return str(self.H[1:])

    def satisfies_assertions(self):
        for i in range(2, len(self.H)):
            assert self.H[i] >= self.H[i // 2]

    def min_element(self):
        return self.H[1]

    def bubble_up(self, index):
        parent = index // 2
        if index > 1 and self.H[index] < self.H[parent]:
            self.H[parent], self.H[index] = self.H[index], self.H[parent]
            self.bubble_up(parent)

    def bubble_down(self, index):
        child = 2 * index
        if child >= len(self.H):
            return
        if child + 1 < len(self.H) and self.H[child + 1] < self.H[child]:
            child += 1
        if self.H[child] < self.H[index]:
            self.H[child], self.H[index] = self.H[index], self.H[child]
            self.bubble_down(child)

    def insert(self, elt):
        self.H.append(elt)
        self.bubble_up(self.size())

    def delete_min(self):
        if self.size() == 0:
            return None
        smallest = self.H[1]
        last = self.H.pop()
        if self.size() > 0:
            self.H[1] = last
            self.bubble_down(1)
        return smallest
```

**Complexity:** insert and delete-min Θ(log n), min Θ(1).

### (C) Code: `TopKHeap`

```python
class TopKHeap:
    def __init__(self, k):
        self.k = k
        self.A = []
        self.H = MinHeap()

    def size(self):
        return len(self.A) + self.H.size()

    def get_jth_element(self, j):
        assert 0 <= j < min(self.k, len(self.A))
        return self.A[j]

    def satisfies_assertions(self):
        for i in range(len(self.A) - 1):
            assert self.A[i] <= self.A[i + 1]
        self.H.satisfies_assertions()
        if self.H.size() > 0:
            assert all(a <= self.H.min_element() for a in self.A)

    def insert_into_A(self, elt):
        self.A.append(elt)
        j = len(self.A) - 1
        while j >= 1 and self.A[j] < self.A[j - 1]:
            self.A[j], self.A[j - 1] = self.A[j - 1], self.A[j]
            j -= 1

    def insert(self, elt):
        if self.size() < self.k:  # strictly less: A still has room
            self.insert_into_A(elt)
        elif elt < self.A[-1]:
            self.H.insert(self.A.pop())
            self.insert_into_A(elt)
        else:
            self.H.insert(elt)

    def delete_top_k(self, j):
        assert self.size() > self.k
        assert 0 <= j < self.k
        self.A.pop(j)
        self.A.append(self.H.delete_min())  # already the largest in A
```

**Watch out:** the test for "A still has room" is `size < k`. With `<=`, element `k+1` is pushed into a full `A`.

## Problem 2: Running median

`Hmax` (max-heap) holds the lower half, `Hmin` (min-heap) the upper half. `Hmin` has the same size as `Hmax`, or one more.

### (A) Insert `e`

**Idea:** put it on the correct side, then rebalance by moving one root across.

```text
if Hmin is empty or e >= min(Hmin): insert e into Hmin
else:                               insert e into Hmax
if size(Hmin) > size(Hmax) + 1: move min(Hmin) to Hmax
if size(Hmax) > size(Hmin):     move max(Hmax) to Hmin
```

**Complexity:** Θ(log n).

### (B) Median

- Equal sizes: `(max(Hmax) + min(Hmin)) / 2`
- Otherwise: `min(Hmin)`

**Complexity:** Θ(1).

### (C) Code: `MaxHeap`

Same as `MinHeap` with the comparisons flipped.

```python
class MaxHeap:
    def __init__(self):
        self.H = [None]

    def size(self):
        return len(self.H) - 1

    def __repr__(self):
        return str(self.H[1:])

    def satisfies_assertions(self):
        for i in range(2, len(self.H)):
            assert self.H[i] <= self.H[i // 2]

    def max_element(self):
        return self.H[1]

    def bubble_up(self, index):
        parent = index // 2
        if index > 1 and self.H[index] > self.H[parent]:
            self.H[parent], self.H[index] = self.H[index], self.H[parent]
            self.bubble_up(parent)

    def bubble_down(self, index):
        child = 2 * index
        if child >= len(self.H):
            return
        if child + 1 < len(self.H) and self.H[child + 1] > self.H[child]:
            child += 1
        if self.H[child] > self.H[index]:
            self.H[child], self.H[index] = self.H[index], self.H[child]
            self.bubble_down(child)

    def insert(self, elt):
        self.H.append(elt)
        self.bubble_up(self.size())

    def delete_max(self):
        if self.size() == 0:
            return None
        largest = self.H[1]
        last = self.H.pop()
        if self.size() > 0:
            self.H[1] = last
            self.bubble_down(1)
        return largest
```

### (C) Code: `MedianMaintainingHeap`

```python
class MedianMaintainingHeap:
    def __init__(self):
        self.hmin = MinHeap()
        self.hmax = MaxHeap()

    def __repr__(self):
        return "Maxheap:" + str(self.hmax) + " Minheap:" + str(self.hmin)

    def satisfies_assertions(self):
        assert self.hmin.size() - self.hmax.size() in (0, 1)
        if self.hmax.size() > 0:
            assert self.hmax.max_element() <= self.hmin.min_element()

    def get_median(self):
        assert self.hmin.size() > 0, "no median of an empty structure"
        if self.hmin.size() == self.hmax.size():
            return (self.hmin.min_element() + self.hmax.max_element()) / 2
        return self.hmin.min_element()

    def balance_heap_sizes(self):
        if self.hmin.size() > self.hmax.size() + 1:
            self.hmax.insert(self.hmin.delete_min())
        elif self.hmax.size() > self.hmin.size():
            self.hmin.insert(self.hmax.delete_max())

    def insert(self, elt):
        if self.hmin.size() == 0 or elt >= self.hmin.min_element():
            self.hmin.insert(elt)
        else:
            self.hmax.insert(elt)
        self.balance_heap_sizes()

    def delete_median(self):
        # odd size: the median is min(hmin). even size: drop the lower middle.
        if self.hmin.size() > self.hmax.size():
            self.hmin.delete_min()
        else:
            self.hmax.delete_max()
        self.balance_heap_sizes()
```

`delete_median` is not asked or tested. For an even size, "delete the median" is a convention (here: the lower middle element).

## Remember

- Heap: Θ(log n) to change, Θ(1) to peek.
- Two heaps facing each other give the middle of a stream.
